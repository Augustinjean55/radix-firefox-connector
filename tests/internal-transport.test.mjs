import test from 'node:test';
import assert from 'node:assert/strict';
import { createInternalTransport } from '../src/internal-transport.mjs';
const request = {source:'background', discriminator:'request', messageId:'test-1', data:{value:1}};
test('routes only to the opposite peer, preserving IDs and trusted tab metadata', async () => {
  const t = createInternalTransport(); const seen = [];
  t.background.subscribe(() => assert.fail('Unexpected self delivery'));
  t.offscreen.subscribe((message, tabId) => seen.push([message, tabId]));
  await t.background.send(request, 42);
  assert.deepEqual(seen, [[request,42]]);
});
test('isolates objects and permits a reply with the same interaction ID', async () => {
  const t = createInternalTransport(); let reply;
  t.background.subscribe(m => { reply = m; });
  t.offscreen.subscribe(async m => {
    m.data.value = 9;
    await t.offscreen.send({source:'offScreen', discriminator:'confirmation', messageId:m.messageId});
  });
  await t.background.send(request);
  assert.equal(request.data.value,1);
  assert.equal(reply.messageId,request.messageId);
});
test('rejects spoofed source, malformed IDs and invalid tab metadata', async () => {
  const t = createInternalTransport(); t.offscreen.subscribe(() => assert.fail('Unexpected delivery'));
  await assert.rejects(t.background.send({...request,source:'offScreen'}), /Invalid internal/);
  await assert.rejects(t.background.send({...request,messageId:''}), /Invalid internal/);
  await assert.rejects(t.background.send(request,-1), /Invalid tab/);
});
test('rejects missing peers, duplicate registrations and closed transport', async () => {
  const t = createInternalTransport();
  await assert.rejects(t.background.send(request), /Peer unavailable/);
  const remove = t.offscreen.subscribe(()=>{});
  assert.throws(()=>t.offscreen.subscribe(()=>{}), /already registered/);
  remove(); await assert.rejects(t.background.send(request), /Peer unavailable/);
  t.close(); await assert.rejects(t.background.send(request), /closed/);
});
test('rejects a peer disconnected before queued delivery', async () => {
  const t = createInternalTransport();
  const remove = t.offscreen.subscribe(()=>assert.fail('Unexpected delivery'));
  const pending = t.background.send(request); remove();
  await assert.rejects(pending,/disconnected/);
});
