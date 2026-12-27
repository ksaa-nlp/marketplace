import hashlib
import json
import pathlib
import unittest
import zipfile


ROOT = pathlib.Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills" / "accessibility-toolbar"
DOWNLOADS = ROOT / "downloads"
MANIFEST = json.loads((DOWNLOADS / "manifest.json").read_text())
ZIP = DOWNLOADS / MANIFEST["archive"]


class AccessibilityToolbarPackageTests(unittest.TestCase):
    def test_plugin_manifest(self):
        manifest = json.loads((ROOT / ".claude-plugin" / "plugin.json").read_text())
        self.assertEqual(manifest["name"], "accessibility-toolbar")
        self.assertEqual(manifest["version"], "0.2.0")
        market = json.loads((ROOT.parents[1] / ".claude-plugin" / "marketplace.json").read_text())
        entries = [entry for entry in market["plugins"] if entry["name"] == manifest["name"]]
        self.assertEqual(len(entries), 1)
        self.assertEqual(entries[0]["version"], manifest["version"])
        self.assertEqual(entries[0]["source"], "./plugins/accessibility-toolbar")
        self.assertEqual(manifest["license"], "MIT")
        self.assertIn("haithamnaddaf", manifest["repository"])

    def test_skill_and_license_are_present(self):
        self.assertTrue((SKILL / "SKILL.md").is_file())
        self.assertTrue((SKILL / "LICENSE").is_file())
        self.assertTrue((ROOT / "LICENSE").is_file())

    def test_archive_hash_matches_manifest(self):
        expected = json.loads((ROOT / "downloads" / "manifest.json").read_text())["sha256"]
        actual = hashlib.sha256(ZIP.read_bytes()).hexdigest()
        self.assertEqual(actual, expected)

    def test_archive_matches_every_skill_file(self):
        with zipfile.ZipFile(ZIP) as archive:
            names = [name for name in archive.namelist() if not name.endswith("/")]
            self.assertEqual(len(names), MANIFEST["fileCount"])
            expected = {"accessibility-toolbar/" + f.relative_to(SKILL).as_posix(): f for f in SKILL.rglob("*") if f.is_file()}
            self.assertEqual(set(names), set(expected))
            for name, path in expected.items():
                self.assertEqual(archive.read(name), path.read_bytes(), name)
        self.assertTrue(all(name.startswith("accessibility-toolbar/") for name in names))
        self.assertIn("accessibility-toolbar/SKILL.md", names)
        self.assertIn("accessibility-toolbar/assets/AccessibilityToolbar.tsx", names)

    def test_manifest_is_valid_json(self):
        data = json.loads((ROOT / "downloads" / "manifest.json").read_text())
        self.assertEqual(data["version"], "5.0.1-rc.1")
        self.assertEqual(data["fileCount"], 13)
        self.assertEqual(data["source"]["license"], "MIT")

    def test_documentation_preserves_scope_limits(self):
        text = (SKILL / "SKILL.md").read_text()
        self.assertIn("React", text)
        self.assertIn("WCAG", text)
        self.assertIn("اختبار", text)

    def test_historical_archive_and_both_checksums(self):
        historical = MANIFEST["previous"]
        self.assertEqual(historical["version"], "5.0.0")
        self.assertEqual(historical["sha256"], "c36cac4575f64af88ebe63969f697ce81420c0989b1759b72478375df5443635")
        old = DOWNLOADS / historical["archive"]
        self.assertEqual(hashlib.sha256(old.read_bytes()).hexdigest(), historical["sha256"])
        with zipfile.ZipFile(old) as archive:
            self.assertEqual(len([n for n in archive.namelist() if not n.endswith("/")]), 12)
        for line in (DOWNLOADS / "SHA256SUMS").read_text().splitlines():
            expected, name = line.split(None, 1)
            self.assertEqual(expected, hashlib.sha256((DOWNLOADS / name).read_bytes()).hexdigest())

    def test_no_v2_archive_is_registered(self):
        manifest = (ROOT / "downloads" / "manifest.json").read_text()
        self.assertNotIn("v2", manifest.lower())


if __name__ == "__main__":
    unittest.main()
