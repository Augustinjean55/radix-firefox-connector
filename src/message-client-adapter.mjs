// Experimental adapter for extension-owned MessageClient instances.
// Never pass these capabilities to content scripts or page contexts.
export function attachMessageClient(endpoint, client) {
  if (!client || typeof client.onMessage !== 'function') throw new TypeError('Invalid MessageClient');
  return endpoint.subscribe((message, tabId) => client.onMessage(message, tabId));
}

// Explicit route selection: callers must determine the destination in trusted
// extension code, rather than deriving it from a dApp-provided field.
export function createMessageSender({endpoint, browserSend, internalSend, toResult}) {
  if ([browserSend, internalSend, toResult].some(fn => typeof fn !== 'function'))
    throw new TypeError('Missing transport dependency');
  return (message, tabId) => {
    const deliver = async () => {
      if (internalSend(message, tabId) === true) {
        await endpoint.send(message, tabId);
      } else {
        await browserSend(message, tabId);
      }
    };
    return toResult(deliver());
  };
}
