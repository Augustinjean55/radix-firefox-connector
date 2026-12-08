import test from 'node:test';
import assert from 'node:assert/strict';
import {createInternalTransport} from '../src/internal-transport.mjs';
import {attachMessageClient,createMessageSender} from '../src/message-client-adapter.mjs';

const message={source:'background',discriminator:'test',messageId:'123'};
test('internal delivery preserves message and tab, without browser broadcast',async()=>{
  const t=createInternalTransport();
  const events=[];
  attachMessageClient(t.offscreen,{onMessage:(m,id)=>events.push([m,id])});
  const send=createMessageSender({endpoint:t.background,browserSend:()=>assert.fail('broadcast'),internalSend:()=>true,toResult:p=>p});
  await send(message,5);
  assert.deepEqual(events,[[message,5]]);
});
test('external delivery uses browser path only',async()=>{
  const t=createInternalTransport();
  const events=[];
  const send=createMessageSender({endpoint:t.background,browserSend:(m,id)=>events.push([m,id]),internalSend:()=>false,toResult:p=>p});
  await send(message,8);
  assert.deepEqual(events,[[message,8]]);
});
test('failed internal delivery does not fall back to browser broadcast',async()=>{
  const t=createInternalTransport();
  const send=createMessageSender({endpoint:t.background,browserSend:()=>assert.fail('unsafe fallback'),internalSend:()=>true,toResult:p=>p});
  await assert.rejects(send(message),/Peer unavailable/);
});
test('invalid clients and missing dependencies rejected',()=>{
  const t=createInternalTransport();
  assert.throws(()=>attachMessageClient(t.background,{}),/Invalid MessageClient/);
  assert.throws(()=>createMessageSender({endpoint:t.background}),/Missing transport/);
});
