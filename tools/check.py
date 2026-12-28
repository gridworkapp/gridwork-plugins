"""Checks the plugin list and every plugin.zip, the way the tablet will.

  python tools/check.py                       checks everything
  python tools/check.py weather-v1.0.0        also checks that this release tag fits, and prints the folder

Uses only Python's own library. Never needs or sees the signing key.
"""
import base64, hashlib, json, re, sys, zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FOLDER = re.compile(r"[a-z0-9]+(-[a-z0-9]+)*")
ID = re.compile(r"gridwork(\.[a-z0-9-]+)+")
VERSION = re.compile(r"[0-9]{1,6}(\.[0-9]{1,6}){0,3}")
MAX_ZIP, MAX_UNPACKED, MAX_MANIFEST = 5 * 1024 * 1024, 10 * 1024 * 1024, 64 * 1024


def stop(why):
    sys.exit("Problem: " + why)


def public_key():
    text = (ROOT / "tools/official-public-key.pem").read_text()
    return "".join(line for line in text.splitlines() if line and not line.startswith("-----"))


def as_numbers(version):
    parts = [int(p) for p in str(version).split(".")]
    return parts + [0] * (4 - len(parts))


def text(entry, key, longest, where):
    value = entry.get(key)
    if not isinstance(value, str) or not value.strip() or len(value) > longest or not value.isprintable():
        stop(f"{where}: {key} must be 1 to {longest} plain characters")
    return value


def read_manifest(folder):
    path = ROOT / folder / "plugin.zip"
    if not path.is_file():
        stop(f"{folder}: plugin.zip is missing")
    if path.stat().st_size > MAX_ZIP:
        stop(f"{folder}: plugin.zip is over 5 MB")
    with zipfile.ZipFile(path) as z:
        if sorted(z.namelist()) != ["classes.dex", "deskdash-plugin.json"]:
            stop(f"{folder}: plugin.zip must hold exactly classes.dex and deskdash-plugin.json")
        if sum(i.file_size for i in z.infolist()) > MAX_UNPACKED or z.getinfo("deskdash-plugin.json").file_size > MAX_MANIFEST:
            stop(f"{folder}: plugin.zip unpacks too big")
        if not z.read("classes.dex").startswith(b"dex\n"):
            stop(f"{folder}: classes.dex isn't Android code")
        return json.loads(z.read("deskdash-plugin.json").decode("utf-8"))


def main():
    listed = json.loads((ROOT / "plugins.json").read_text(encoding="utf-8"))
    if listed.get("format") != 1 or not isinstance(listed.get("plugins"), list):
        stop("plugins.json needs format 1 and a list of plugins")
    categories = [c.get("id") for c in listed.get("categories", [])]
    for c in listed.get("categories", []):
        if not FOLDER.fullmatch(str(c.get("id"))):
            stop(f"category id {c.get('id')!r} isn't valid")
        text(c, "name", 24, "categories")
    if len(set(categories)) != len(categories) or len(categories) > 12:
        stop("a category is listed twice, or there are more than 12")
    ids, folders, versions = set(), set(), {}
    key = base64.b64decode(public_key())
    for entry in listed["plugins"]:
        folder, plugin_id = entry.get("folder", ""), entry.get("id", "")
        if not FOLDER.fullmatch(folder) or folder == "tools" or folder in folders:
            stop(f"plugins.json: folder \"{folder}\" isn't valid or is listed twice")
        if not ID.fullmatch(plugin_id) or plugin_id in ids:
            stop(f"{folder}: id \"{plugin_id}\" isn't valid or is listed twice")
        folders.add(folder)
        ids.add(plugin_id)
        text(entry, "name", 60, folder)
        text(entry, "description", 160, folder)
        for key, longest in (("note", 80), ("adds", 80), ("needsGear", 120)):
            if key in entry:
                text(entry, key, longest, folder)
        if entry.get("category") not in categories:
            stop(f"{folder}: category {entry.get('category')!r} isn't in the list of categories")
        words = entry.get("keywords", [])
        if not isinstance(words, list) or len(words) > 20 or not all(isinstance(w, str) and 0 < len(w) <= 30 for w in words):
            stop(f"{folder}: keywords must be up to 20 short words")
        if not (ROOT / folder / "README.md").is_file():
            stop(f"{folder}: README.md is missing")
        manifest = read_manifest(folder)
        if manifest.get("id") != plugin_id:
            stop(f"{folder}: plugin.zip has another id")
        if not VERSION.fullmatch(str(manifest.get("version", ""))):
            stop(f"{folder}: plugin.zip has no valid version")
        if base64.b64decode(manifest.get("publicKey", "")) != key:
            stop(f"{folder}: plugin.zip doesn't carry GridWork's public key")
        versions[folder] = manifest["version"]
        # "version" is the newest RELEASED one: it is added or raised only after its release is out,
        # so a tablet never looks for a release that isn't there yet.
        if "version" in entry:
            if not VERSION.fullmatch(str(entry["version"])):
                stop(f"{folder}: version in plugins.json isn't valid")
            if as_numbers(entry["version"]) > as_numbers(manifest["version"]):
                stop(f"{folder}: plugins.json is ahead of plugin.zip")
        if "app" in entry and (type(entry["app"]) is not int or entry["app"] < 1):
            stop(f"{folder}: app must be a whole number from 1")
    for entry in listed["plugins"]:
        for need in entry.get("needs", []):
            if need not in ids:
                stop(f"{entry['folder']}: needs \"{need}\", which isn't listed")
    for path in ROOT.glob("*/plugin.zip"):
        if path.parent.name not in folders:
            stop(f"{path.parent.name} isn't in plugins.json")

    if len(sys.argv) > 1:
        match = re.fullmatch(r"(.+)-v([0-9.]+)", sys.argv[1])
        if not match or versions.get(match[1]) != match[2]:
            stop(f"the tag {sys.argv[1]!r} doesn't match a plugin and its version")
        digest = hashlib.sha256((ROOT / match[1] / "plugin.zip").read_bytes()).hexdigest()
        print(f"{match[1]} {match[2]}, sha256 {digest}", file=sys.stderr)
        print(match[1])
    else:
        print(f"{len(versions)} plugins, all fine")


if __name__ == "__main__":
    main()
