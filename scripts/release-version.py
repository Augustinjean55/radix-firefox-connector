"""Calculate a release input fingerprint and manage published version metadata."""
import argparse
import hashlib
import json
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
INPUTS = [
    "src", "patches", "scripts", "tests", "upstream.lock",
    "package.json", "package-lock.json", "LICENSE",
    ".github/workflows/firefox-build.yml",
]
VERSION = re.compile(r"(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)")
MARKER = re.compile(r"<!-- build-source:([a-f0-9]{64}) -->")


def load_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def write_json(path, obj):
    path.write_text(json.dumps(obj, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def fingerprint():
    names = subprocess.check_output(
        ["git", "-C", str(ROOT), "ls-files", "-z", "--", *INPUTS]
    ).decode().split("\0")
    digest = hashlib.sha256()
    for name in sorted(filter(None, names)):
        path = ROOT / name
        if name in ("package.json", "package-lock.json"):
            obj = load_json(path)
            obj.pop("version", None)
            if name == "package-lock.json":
                obj.get("packages", {}).get("", {}).pop("version", None)
            data = json.dumps(obj, sort_keys=True, separators=(",", ":")).encode()
        else:
            data = path.read_bytes()
        digest.update(name.encode() + b"\0" + hashlib.sha256(data).digest())
    return digest.hexdigest()


def next_version(base, source, readme):
    match = VERSION.fullmatch(base)
    if not match:
        raise ValueError("Invalid base version")
    previous = MARKER.search(readme)
    if previous and previous.group(1) == source:
        return base
    major, minor, patch = map(int, match.groups())
    return f"{major}.{minor}.{patch + 1}"


def set_version(version):
    if not VERSION.fullmatch(version):
        raise ValueError("Invalid release version")
    package = ROOT / "package.json"
    lock = ROOT / "package-lock.json"
    p, l = load_json(package), load_json(lock)
    p["version"] = l["version"] = l["packages"][""]["version"] = version
    write_json(package, p)
    write_json(lock, l)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("fingerprint")
    choose = sub.add_parser("next")
    choose.add_argument("base")
    choose.add_argument("source")
    choose.add_argument("readme", type=Path)
    update = sub.add_parser("set")
    update.add_argument("version")
    args = parser.parse_args()
    if args.command == "fingerprint":
        print(fingerprint())
    elif args.command == "next":
        print(next_version(args.base, args.source, args.readme.read_text(encoding="utf-8")))
    else:
        set_version(args.version)


if __name__ == "__main__":
    main()
