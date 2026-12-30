"""Makes index.json, the one file tablets read to browse plugins and look for updates.

  python tools/make_index.py out/index.json

It looks at this repository's releases and at every public repository with the topic
gridwork-plugin, takes the newest release of each, and lists the ones whose plugin.zip is well
formed and whose signature matches the key inside it.

A stranger's repository can never stop the run: whatever goes wrong with it, it is left out with a
line in the log. GridWork's own plugins go in first and are the opposite: if one can't be read, the
run fails loudly and the last good list stays online. Community entries stop early enough that the
tablet (which refuses a list over 1 MB as a whole) can always read it.

The list is a convenience, never a promise: a tablet checks the signature again itself. Plugin code
is never run here, only the manifest is read. Uses only Python's own library and openssl.
GITHUB_TOKEN (optional) only raises GitHub's request limit and goes to api.github.com alone.
"""
import base64, datetime, hashlib, io, json, os, re, subprocess, sys, tempfile, unicodedata
import urllib.error, urllib.parse, urllib.request, zipfile
from pathlib import Path

from notes import bullets, readme_notes

ROOT = Path(__file__).resolve().parent.parent
OWNER, LIBRARY, TOPIC = "gridworkapp", "gridworkapp/gridwork-plugins", "gridwork-plugin"
MAX_ZIP, MAX_SIG, MAX_UNPACKED, MAX_MANIFEST = 5 << 20, 256, 10 << 20, 64 << 10
MAX_REPOS = 300
# The tablet's own limits for index.json (PluginLibrary.kt), and where community entries stop.
MAX_INDEX, MAX_ENTRIES, COMMUNITY_ROOM = 1 << 20, 500, 700 << 10
MAX_LEVEL = 1_000_000  # minAppApi is a small whole number
REPO = re.compile(r"[A-Za-z0-9-]{1,39}/[A-Za-z0-9._-]{1,100}")
TAG = re.compile(r"[A-Za-z0-9][A-Za-z0-9._-]{0,79}")
ID = re.compile(r"[a-z0-9]+(\.[a-z0-9-]+)+")
VERSION = re.compile(r"[0-9]{1,6}(\.[0-9]{1,6}){0,3}")


class Skip(Exception):
    """Why a plugin is left out of the list."""


def get(url, cap, token=False):
    request = urllib.request.Request(url, headers={"User-Agent": "GridWork"})
    if token and os.environ.get("GITHUB_TOKEN"):
        # "unredirected": never passed on to another address.
        request.add_unredirected_header("Authorization", "Bearer " + os.environ["GITHUB_TOKEN"])
    with urllib.request.urlopen(request, timeout=30) as answer:
        data = answer.read(cap + 1)
    if len(data) > cap:
        raise Skip("too big")
    return data


def api(path):
    return json.loads(get("https://api.github.com/" + path, 8 << 20, token=True))


def clean(value, longest):
    """One plain line of text: no control or hidden characters, cut short."""
    if not isinstance(value, str):
        return ""
    value = "".join(" " if c.isspace() else c for c in value if c.isspace() or unicodedata.category(c)[0] != "C")
    return " ".join(value.split())[:longest].strip()


def numbers(version):
    parts = [int(p) for p in version.split(".")]
    return parts + [0] * (4 - len(parts))


def pem_key(path):
    lines = path.read_text().splitlines()
    return base64.b64decode("".join(l for l in lines if l and not l.startswith("-----")))


def signed_by(der, zip_bytes, signature):
    with tempfile.TemporaryDirectory() as folder:
        d = Path(folder)
        text = base64.encodebytes(der).decode()
        (d / "key.pem").write_text(f"-----BEGIN PUBLIC KEY-----\n{text}-----END PUBLIC KEY-----\n")
        (d / "zip").write_bytes(zip_bytes)
        (d / "sig").write_bytes(signature)
        done = subprocess.run(["openssl", "dgst", "-sha256", "-verify", "key.pem", "-signature", "sig", "zip"],
                              cwd=d, capture_output=True, timeout=30)
    return done.returncode == 0


def fingerprint(der):
    digest = hashlib.sha256(der).hexdigest().upper()
    return " ".join(digest[i:i + 4] for i in range(0, 64, 4))


def read_release(repo, tag):
    """The facts about one release, read from its own signed zip."""
    if not REPO.fullmatch(repo) or not TAG.fullmatch(tag):
        raise Skip("odd repo or tag name")
    base = f"https://github.com/{repo}/releases/download/{tag}/plugin.zip"
    data, signature = get(base, MAX_ZIP), get(base + ".sig", MAX_SIG)
    with zipfile.ZipFile(io.BytesIO(data)) as z:
        if sorted(z.namelist()) != ["classes.dex", "deskdash-plugin.json"]:
            raise Skip("unexpected files in plugin.zip")
        # The tablet reads stored and deflated only; other kinds can unpack without any limit.
        if any(i.compress_type not in (zipfile.ZIP_STORED, zipfile.ZIP_DEFLATED) for i in z.infolist()):
            raise Skip("unknown kind of compression")
        if sum(i.file_size for i in z.infolist()) > MAX_UNPACKED or z.getinfo("deskdash-plugin.json").file_size > MAX_MANIFEST:
            raise Skip("unpacks too big")
        manifest = json.loads(z.read("deskdash-plugin.json").decode("utf-8"))
    if not isinstance(manifest, dict):
        raise Skip("the manifest isn't a set of named values")
    plugin_id, version, level = manifest.get("id"), manifest.get("version"), manifest.get("minAppApi")
    if not isinstance(plugin_id, str) or len(plugin_id) > 64 or not ID.fullmatch(plugin_id):
        raise Skip("no valid id")
    if not isinstance(version, str) or not VERSION.fullmatch(version):
        raise Skip("no valid version")
    if type(level) is not int or not 0 < level <= MAX_LEVEL:
        raise Skip("no minAppApi")
    public_key = manifest.get("publicKey")
    if not isinstance(public_key, str):
        raise Skip("no publicKey")
    key = base64.b64decode(public_key, validate=True)
    if not signed_by(key, data, signature):
        raise Skip("the signature doesn't match")
    ours = key == pem_key(ROOT / "tools/official-public-key.pem")
    # GridWork's account, key and ids always go together (this also leaves our own test plugin out).
    if len({ours, repo.split("/")[0].lower() == OWNER, plugin_id.startswith("gridwork.")}) != 1:
        raise Skip("GridWork's account, key and id don't go together")
    name = clean(manifest.get("name"), 60)
    if not name:
        raise Skip("no name")
    return {"repo": repo, "tag": tag, "id": plugin_id, "name": name,
            "description": clean(manifest.get("description"), 160), "version": version,
            "author": clean(manifest.get("author"), 60), "api": level,
            "sha256": hashlib.sha256(data).hexdigest(), "signer": fingerprint(key)}


def noted(lines):
    """What's new in this version, left out when nobody wrote it down."""
    return {"notes": lines} if lines else {}


def library(listed):
    """GridWork's own plugins: the newest release of each folder in plugins.json."""
    tags = []
    for page in range(1, 11):
        found = api(f"repos/{LIBRARY}/releases?per_page=100&page={page}")
        tags += [r["tag_name"] for r in found if not r["draft"] and not r["prerelease"]]
        if len(found) < 100:
            break
    for entry in listed["plugins"]:
        start = entry["folder"] + "-v"
        versions = [t[len(start):] for t in tags if t.startswith(start) and VERSION.fullmatch(t[len(start):])]
        if not versions:
            print(f"- {entry['folder']}: not released yet")
            continue
        version = max(versions, key=numbers)
        facts = read_release(LIBRARY, start + version)
        if facts["id"] != entry["id"] or facts["version"] != version:
            raise SystemExit(f"{entry['folder']}: the release doesn't match plugins.json")
        extra = {k: v for k, v in entry.items() if k != "id"}
        yield {**facts, **extra, **noted(readme_notes(entry["folder"], version))}


def others(categories):
    """Every other public repository with the topic."""
    repos = []
    for page in range(1, MAX_REPOS // 100 + 1):
        query = urllib.parse.quote(f"topic:{TOPIC} archived:false fork:false", safe=":")
        found = api(f"search/repositories?q={query}&sort=stars&per_page=100&page={page}")["items"]
        repos += found
        if len(found) < 100:
            break
    for repo in repos:
        name = "a repository"
        try:
            name = repo["full_name"]
            if name.lower() == LIBRARY or repo.get("disabled") or repo.get("private"):
                continue
            release = api(f"repos/{name}/releases/latest")
            facts = {**read_release(name, release["tag_name"]), **noted(bullets(release.get("body") or ""))}
            picked = [t[len("gridwork-"):] for t in repo.get("topics", []) if t.startswith("gridwork-")]
            category = next((c for c in picked if c in categories), None)
        except Skip as why:
            print(f"- {name}: left out, {why}")
            continue
        except urllib.error.HTTPError as e:
            if rate_limited(e):
                raise  # GitHub's limit, nobody's repository: keep the last good list instead of a short one
            print(f"- {name}: left out, {'no plugin release' if e.code == 404 else f'error {e.code}'}")
            continue
        except Exception as e:  # a stranger's repository may never stop the list
            print(f"- {name}: left out, unreadable ({type(e).__name__})")
            continue
        yield {**facts, **({"category": category} if category else {})}


def rate_limited(error):
    headers = error.headers or {}
    return error.code == 429 or (error.code == 403 and (
        headers.get("x-ratelimit-remaining") == "0" or headers.get("retry-after") is not None))


def size(value):
    return len(json.dumps(value, ensure_ascii=False).encode("utf-8"))


def build(listed, made):
    """The whole list: GridWork's own first, then community entries while there is room."""
    categories = listed.get("categories", [])
    plugins, seen = [], set()

    def add(p):
        # The first one listed keeps an id: GridWork's own, then the most starred.
        if p["id"] in seen:
            print(f"- {p['repo']}: left out, {p['id']} is already listed")
            return
        seen.add(p["id"])
        plugins.append(p)
        print(f"+ {p['id']} {p['version']}")

    for p in library(listed):  # any failure here stops the run
        add(p)
    index = {"format": 1, "made": made, "categories": categories, "plugins": plugins}
    used = size(index)
    if not plugins:
        raise SystemExit("None of GridWork's own plugins were found")
    if used > MAX_INDEX or len(plugins) > MAX_ENTRIES:
        raise SystemExit("GridWork's own plugins are already more than a tablet reads")
    for p in others({c["id"] for c in categories}):
        more = size(p) + 2  # and the ", " before it
        if len(plugins) >= MAX_ENTRIES or used + more > COMMUNITY_ROOM:
            print("- the list is full: the remaining community plugins are left out")
            break
        before = len(plugins)
        add(p)
        if len(plugins) > before:
            used += more
    return index


def main():
    listed = json.loads((ROOT / "plugins.json").read_text(encoding="utf-8"))
    made = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    index = build(listed, made)
    out = Path(sys.argv[1])
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(index, ensure_ascii=False), encoding="utf-8", newline="\n")
    print(f"{len(index['plugins'])} plugins, {out.stat().st_size} bytes")


if __name__ == "__main__":
    main()
