"""Tests for make_index.py: broken community plugins are left out, never stop the list, and the
list stays small enough for a tablet. No network and no keys: GitHub is faked.

  python -m unittest discover -s tools -p "test_*.py"
"""
import base64, contextlib, email.message, http.client, io, json, unittest, urllib.error, zipfile
from unittest import mock

import make_index as m

LISTED = {"categories": [{"id": "home", "name": "Home"}], "plugins": [{"folder": "good", "id": "gridwork.good"}]}
OFFICIAL_KEY = m.pem_key(m.ROOT / "tools/official-public-key.pem")


def plugin_zip(plugin_id="com.example.fine", manifest=None, key=b"someone", compression=zipfile.ZIP_DEFLATED, **changes):
    if manifest is None:
        manifest = {"id": plugin_id, "name": "Fine", "version": "1.0.0", "minAppApi": 2,
                    "publicKey": base64.b64encode(key).decode(), **changes}
    out = io.BytesIO()
    with zipfile.ZipFile(out, "w", compression) as z:
        z.writestr("classes.dex", b"dex\n")
        z.writestr("deskdash-plugin.json", json.dumps(manifest))
    return out.getvalue()


OFFICIAL_ZIP = plugin_zip("gridwork.good", key=OFFICIAL_KEY)


def http_error(code, **headers):
    message = email.message.Message()
    for name, value in headers.items():
        message[name.replace("_", "-")] = value
    return urllib.error.HTTPError("https://example.invalid", code, "no", message, None)


class MakeIndexTest(unittest.TestCase):
    def run_build(self, strangers, official=OFFICIAL_ZIP, repos=None, releases=None):
        """strangers: repo name -> zip bytes, or an exception to raise while downloading it."""
        releases = releases or {}
        repos = repos if repos is not None else [{"full_name": n} for n in strangers]

        def api(path):
            if path.startswith(f"repos/{m.LIBRARY}/releases"):
                return [{"tag_name": "good-v1.0.0", "draft": False, "prerelease": False}]
            if path.startswith("search/"):
                return {"items": repos if path.endswith("&page=1") else []}
            name = path[len("repos/"):-len("/releases/latest")]
            answer = releases.get(name, {"tag_name": "v1", "body": "- new"})
            if isinstance(answer, Exception):
                raise answer
            return answer

        def get(url, cap, token=False):
            if url.endswith(".sig"):
                return b"sig"
            repo = url.split("github.com/")[1].split("/releases/")[0]
            data = official if repo == m.LIBRARY else strangers[repo]
            if isinstance(data, Exception):
                raise data
            return data

        with mock.patch.object(m, "api", api), mock.patch.object(m, "get", get), \
                mock.patch.object(m, "signed_by", lambda *a: True), \
                mock.patch.object(m, "readme_notes", lambda *a: ["x"]), contextlib.redirect_stdout(io.StringIO()):
            return m.build(LISTED, "now")

    def ids(self, index):
        return [p["id"] for p in index["plugins"]]

    def test_broken_repositories_are_left_out(self):
        damaged = bytearray(plugin_zip())
        damaged[45:60] = b"\xff" * 15
        strangers = {
            "a/list": plugin_zip(manifest=[1, 2]),
            "a/text": plugin_zip(manifest="hi"),
            "a/key-type": plugin_zip(publicKey=5),
            "a/id-type": plugin_zip(id=["x"]),
            "a/level-type": plugin_zip(minAppApi="2"),
            "a/level-huge": plugin_zip(minAppApi=10 ** 100),
            "a/bad-zip": b"this is not a zip",
            "a/damaged": bytes(damaged),
            "a/compression": plugin_zip(compression=zipfile.ZIP_LZMA),
            "a/cut-off": http.client.IncompleteRead(b"half"),
            "a/oversized": m.Skip("too big"),
            "a/unpacks-big": plugin_zip(description="x" * (m.MAX_MANIFEST + 1)),
            "a/forbidden": http_error(403),
            "a/server": http_error(500),
            "a/anything": TypeError("surprise"),
            "z/fine": plugin_zip(),
        }
        self.assertEqual(["gridwork.good", "com.example.fine"], self.ids(self.run_build(strangers)))

    def test_odd_answers_from_the_api_are_left_out(self):
        strangers = {"a/no-tag": plugin_zip(), "a/list": plugin_zip(), "a/topics": plugin_zip("com.example.two"),
                     "z/fine": plugin_zip()}
        repos = [None, {}, {"full_name": 5}, {"full_name": "a/no-tag"}, {"full_name": "a/list"},
                 {"full_name": "a/topics", "topics": [7]}, {"full_name": "z/fine"}]
        index = self.run_build(strangers, repos=repos, releases={"a/no-tag": {}, "a/list": [1]})
        self.assertEqual(["gridwork.good", "com.example.fine"], self.ids(index))

    def test_a_broken_official_plugin_fails_the_run(self):
        for broken in (b"junk", m.Skip("too big"), http.client.IncompleteRead(b""), plugin_zip("gridwork.other", key=OFFICIAL_KEY)):
            with self.subTest(broken=type(broken).__name__), self.assertRaises(BaseException):
                self.run_build({}, official=broken)

    def test_the_rate_limit_keeps_the_last_list(self):
        for error in (http_error(429), http_error(403, x_ratelimit_remaining="0"), http_error(403, retry_after="60")):
            with self.assertRaises(urllib.error.HTTPError):
                self.run_build({"a/x": plugin_zip()}, releases={"a/x": error})

    def test_community_entries_stop_before_the_tablet_limit(self):
        strangers = {f"a/p{i}": plugin_zip(f"com.example.p{i}", name="é" * 60, description="é" * 160, author="é" * 60)
                     for i in range(300)}
        with mock.patch.object(m, "COMMUNITY_ROOM", 20 << 10):
            index = self.run_build(strangers)
        written = len(json.dumps(index, ensure_ascii=False).encode("utf-8"))
        self.assertLessEqual(written, 20 << 10)
        self.assertGreater(len(index["plugins"]), 10)
        self.assertEqual("gridwork.good", index["plugins"][0]["id"])
        with mock.patch.object(m, "MAX_ENTRIES", 3):
            self.assertEqual(3, len(self.run_build(strangers)["plugins"]))


if __name__ == "__main__":
    unittest.main()
