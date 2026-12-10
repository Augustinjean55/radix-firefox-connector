"""Install the XPI temporarily and exercise the dApp bridge on loopback."""
import argparse
import http.server
import json
from pathlib import Path
import socket
import subprocess
import threading
import time
from urllib.request import Request, urlopen


def wait_for(check, seconds=15):
    deadline = time.monotonic() + seconds
    while time.monotonic() < deadline:
        result = check()
        if result:
            return result
        time.sleep(0.1)
    raise AssertionError("Timed out waiting for Firefox")


class Page(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header("Content-Type", "text/html")
        self.end_headers()
        self.wfile.write(b"<!doctype html><title>Connector test page</title>")

    def log_message(self, *_):
        pass


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("xpi", type=Path)
    parser.add_argument("--firefox", default="firefox")
    parser.add_argument("--geckodriver", default="geckodriver")
    args = parser.parse_args()

    with socket.socket() as sock:
        sock.bind(("127.0.0.1", 0))
        port = sock.getsockname()[1]

    endpoint = f"http://127.0.0.1:{port}"

    def command(path, body=None, method=None):
        data = None if body is None else json.dumps(body).encode()
        request = Request(endpoint + path, data=data, method=method,
                          headers={"Content-Type": "application/json"})
        with urlopen(request, timeout=30) as response:
            return json.load(response)["value"]

    def driver_ready():
        try:
            return command("/status")["ready"]
        except OSError:
            return False

    with http.server.ThreadingHTTPServer(("127.0.0.1", 0), Page) as page:
        threading.Thread(target=page.serve_forever, daemon=True).start()
        driver = subprocess.Popen([args.geckodriver, "--port", str(port)])
        try:
            wait_for(driver_ready)
            session = command("/session", {"capabilities": {"alwaysMatch": {
                "browserName": "firefox",
                "moz:firefoxOptions": {"binary": args.firefox, "args": ["-headless"]},
            }}})["sessionId"]

            def wd(path, body=None, method=None):
                return command(f"/session/{session}{path}", body, method)

            def js(script, *values):
                return wd("/execute/sync", {"script": script, "args": values})

            try:
                addon = wd("/moz/addon/install", {"path": str(args.xpi.resolve()), "temporary": True})
                assert addon == "stokenet-test@radix-firefox-connector.invalid", addon
                wd("/url", {"url": f"http://127.0.0.1:{page.server_port}/"})
                js("""window.replies = [];
                      window.addEventListener('radix#chromeExtension#receive',
                        event => window.replies.push(event.detail));
                      window.askConnector = detail => window.dispatchEvent(
                        new CustomEvent('radix#chromeExtension#send', { detail }));""")

                def status():
                    return js("""window.askConnector({discriminator: 'extensionStatus'});
                                 return window.replies.find(reply => reply.eventType === 'extensionStatus');""")

                assert wait_for(status)["isWalletLinked"] is False
                original = wd("/window")
                js("""window.askConnector({
                      interactionId: crypto.randomUUID(),
                      metadata: { origin: location.origin, networkId: 1, version: 2,
                                  dAppDefinitionAddress: 'account_rdx1test' },
                      items: { discriminator: 'transaction',
                               send: { transactionManifest: 'DROP_ALL_PROOFS;', version: 1 } }
                    });""")
                assert wait_for(lambda: js("""return window.replies.find(
                    reply => reply.discriminator === 'failure');"""))["error"] == "wrongNetwork"

                warning = wait_for(lambda: next((handle for handle in wd("/window/handles")
                                                 if handle != original), None))
                wd("/window", {"handle": warning})
                wait_for(lambda: js("return document.getElementById('requested')?.innerText === 'Mainnet';"))
                assert "Wrong Network" in js("return document.body.innerText;")
                assert "Stokenet" in js("return document.body.innerText;")
                js("document.getElementById('confirm').click();")
                wait_for(lambda: warning not in wd("/window/handles"))
                wd("/window", {"handle": original})
                js("""window.stokenetInteraction = {
                      interactionId: crypto.randomUUID(),
                      metadata: { origin: location.origin, networkId: 2, version: 2,
                                  dAppDefinitionAddress: 'account_tdx_2_test' },
                      items: { discriminator: 'unauthorizedRequest' }
                    };
                    window.askConnector(window.stokenetInteraction);
                    window.askConnector(window.stokenetInteraction);""")
                wait_for(lambda: js("""return window.replies.find(reply =>
                    reply.interactionId === window.stokenetInteraction.interactionId &&
                    reply.discriminator === 'failure' && reply.error === 'invalidRequest');"""))
                wait_for(lambda: js("""return window.replies.find(reply =>
                    reply.interactionId === window.stokenetInteraction.interactionId &&
                    reply.discriminator === 'failure' && reply.error === 'walletNotLinked');"""))

                popup = wait_for(lambda: next((handle for handle in wd("/window/handles")
                                               if handle != original), None))
                wd("/window", {"handle": popup})
                wait_for(lambda: js("return Boolean(document.querySelector('svg[width=\"162\"]'));"))
                assert "Link New Connector" in js("return document.body.innerText;")
                assert "Stokenet Test" in js("return document.body.innerText;")
                rtc_ok = wd("/execute/async", {"args": [], "script": """
                    const done = arguments[arguments.length - 1];
                    const left = new RTCPeerConnection({iceServers: []});
                    const right = new RTCPeerConnection({iceServers: []});
                    const channel = left.createDataChannel('stokenet-smoke');
                    const finish = value => { left.close(); right.close(); done(value); };
                    left.onicecandidate = event => {
                      if (event.candidate) right.addIceCandidate(event.candidate).catch(() => finish(false));
                    };
                    right.onicecandidate = event => {
                      if (event.candidate) left.addIceCandidate(event.candidate).catch(() => finish(false));
                    };
                    right.ondatachannel = event => {
                      event.channel.onmessage = message => finish(message.data === 'ready');
                    };
                    channel.onopen = () => channel.send('ready');
                    (async () => {
                      await left.setLocalDescription(await left.createOffer());
                      await right.setRemoteDescription(left.localDescription);
                      await right.setLocalDescription(await right.createAnswer());
                      await left.setRemoteDescription(right.localDescription);
                    })().catch(() => finish(false));
                """})
                assert rtc_ok, "WebRTC data channel failed in the extension document"
                print("Firefox temporary install, dApp status, Mainnet and replay rejection, unlinked-wallet response, pairing QR, and WebRTC data channel passed.")
            finally:
                wd("", method="DELETE")
        finally:
            driver.terminate()
            driver.wait(timeout=10)
            page.shutdown()


if __name__ == "__main__":
    main()
