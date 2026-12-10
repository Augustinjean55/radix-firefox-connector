# Attribution and modification notice

This independent Firefox port is derived from Radix's [connector-extension](https://github.com/radixdlt/connector-extension) at commit `4369d43e3dd8618896ec8998d2667236ebc3f0b9`.

Upstream material remains subject to its original copyright and attribution notices and the modified Apache license in LICENSE. The source checkout is prepared from the pinned revision; the Firefox port changes are identified in `patches/firefox.patch`. Additional port code, build scripts, tests and documentation reside in this repository. The following upstream paths are modified or added by that patch:

- `.npmrc`
- `package.json`
- `src/chrome/background/background.ts`
- `src/chrome/background/chromium.ts`
- `src/chrome/background/message-handler.ts`
- `src/chrome/background/router/clients/content-script.ts`
- `src/chrome/content-script/content-script.ts`
- `src/chrome/content-script/handleInboundMessage.ts`
- `src/chrome/content-script/handleOutboundMessage.ts`
- `src/chrome/dapp/dapp-client.ts`
- `src/chrome/helpers/chrome-local-store.ts`
- `src/chrome/helpers/chrome-notifications.ts`
- `src/chrome/helpers/close-popup-by-id.ts`
- `src/chrome/helpers/create-and-focus-tab.ts`
- `src/chrome/helpers/create-or-focus-popup-window.ts`
- `src/chrome/helpers/focus-tab.ts`
- `src/chrome/helpers/focus-window.ts`
- `src/chrome/helpers/get-active-tab.ts`
- `src/chrome/helpers/get-active-window.ts`
- `src/chrome/helpers/get-extension-tabs-by-url.ts`
- `src/chrome/helpers/get-popup-id.ts`
- `src/chrome/helpers/get-tab-by-id.ts`
- `src/chrome/helpers/get-tabs-by-origin.ts`
- `src/chrome/helpers/open-pairing-popup.ts`
- `src/chrome/helpers/send-message-to-tab.ts`
- `src/chrome/helpers/send-message.ts`
- `src/chrome/helpers/set-item.ts`
- `src/chrome/helpers/set-popup-id.ts`
- `src/chrome/messages/message-client.ts`
- `src/chrome/messages/send-message.ts`
- `src/chrome/offscreen/chromium.ts`
- `src/chrome/offscreen/index.html`
- `src/chrome/offscreen/offscreen.ts`
- `src/chrome/offscreen/wallet-connection/factory.ts`
- `src/chrome/offscreen/wallet-connection/message-handler.ts`
- `src/chrome/offscreen/wallet-connection/messages-router.ts`
- `src/chrome/offscreen/wallet-connection/wallet-connection-client.ts`
- `src/config.ts`
- `src/firefox/account-list.test.ts`
- `src/firefox/background.html`
- `src/firefox/background.ts`
- `src/firefox/internal-transport.d.mts`
- `src/firefox/launcher.html`
- `src/firefox/launcher.ts`
- `src/firefox/manifest.json`
- `src/firefox/message-client-adapter.d.mts`
- `src/firefox/platform.ts`
- `src/firefox/stokenet.spec.ts`
- `src/firefox/stokenet.ts`
- `src/firefox/transport.ts`
- `src/firefox/webrtc-build.ts`
- `src/firefox/webrtc.spec.ts`
- `src/firefox/wrong-network-window.ts`
- `src/firefox/wrong-network.css`
- `src/firefox/wrong-network.html`
- `src/firefox/wrong-network.ts`
- `src/ledger/schemas.ts`
- `src/options/index.ts`
- `src/options/options.tsx`
- `src/pairing/components/pairing-header.tsx`
- `src/pairing/index.html`
- `src/pairing/pairing.tsx`
- `src/pairing/state/connections.ts`
- `vite.config.ts`
- `vite.firefox.config.ts`

No affiliation with or endorsement by Radix is claimed. The upstream license does not grant trademark rights for derivative works. Public distribution of the current branding requires separate review and, where needed, permission or replacement. Retain the upstream license and applicable notices in any distribution.
