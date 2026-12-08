// Experimental in-process transport, not exposed to browser content scripts.
// Only extension-owned code may receive these endpoint capabilities.
export function createInternalTransport() {
  const handlers = new Map();
  let closed = false;
  function endpoint(peer, other) {
    return Object.freeze({
      subscribe(handler) {
        if (closed) throw new Error('Transport closed');
        if (typeof handler !== 'function') throw new TypeError('Expected handler');
        if (handlers.has(peer)) throw new Error('Endpoint already registered');
        handlers.set(peer, handler);
        return () => { if (handlers.get(peer) === handler) handlers.delete(peer); };
      },
      async send(message, tabId) {
        if (closed) throw new Error('Transport closed');
        if (!message || typeof message !== 'object' || Array.isArray(message) ||
            typeof message.messageId !== 'string' || !message.messageId ||
            typeof message.discriminator !== 'string' || !message.discriminator ||
            message.source !== peer) throw new Error('Invalid internal message');
        if (tabId !== undefined && (!Number.isSafeInteger(tabId) || tabId < 0))
          throw new Error('Invalid tab ID');
        const target = handlers.get(other);
        if (!target) throw new Error('Peer unavailable');
        const copy = structuredClone(message);
        // Delivery is asynchronous, like runtime messaging. No self-delivery.
        await Promise.resolve();
        if (closed || handlers.get(other) !== target) throw new Error('Peer disconnected');
        await target(copy, tabId);
      }
    });
  }
  return Object.freeze({
    background: endpoint('background', 'offScreen'),
    offscreen: endpoint('offScreen', 'background'),
    close() { closed = true; handlers.clear(); }
  });
}
