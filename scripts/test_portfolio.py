import json
import runpy
import tempfile
import unittest
from pathlib import Path

generate = runpy.run_path("scripts/generate-portfolio.py")["generate"]


class PortfolioTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.folder = Path(temp.name)
        self.path = self.folder / "cybersuper.md"
        self.source = Path("projects/cybersuper.md").read_text(encoding="utf-8")

    def test_registry(self):
        output = generate(Path("projects"))
        self.assertEqual(output, generate(Path("projects")))
        slugs = [item["slug"] for item in json.loads(output)]
        self.assertEqual(slugs, sorted(set(slugs)))
        self.assertTrue({"cybersuper", "home-pro", "paw-vision", "story-scout",
                         "through-baby-eyes", "work-bench"} <= set(slugs))

    def test_private_fields_and_body_excluded(self):
        self.path.write_text(self.source.replace("---\n", "---\nnotes: OMIT_ME\n", 1)
                             + "\nOMIT_ME")
        self.assertNotIn("OMIT_ME", generate(self.folder))

    def test_invalid_profiles(self):
        for value in ("", "status: unknown", "status: active\nstatus: paused",
                      "status: [", "status: null"):
            with self.subTest(value=value):
                self.path.write_text(self.source.replace("status: active", value))
                with self.assertRaises(ValueError):
                    generate(self.folder)

    def test_shared_registry(self):
        entries = json.loads(generate(Path("projects"), Path("shared-components/README.md")))
        url = "https://github.com/tuachotu/storyscout-llm-client"
        matches = [item for item in entries if url in item["repositories"]]
        self.assertEqual(len(matches), 1)
        self.assertEqual(matches[0]["category"], "shared-engineering-component")
        self.assertNotIn("Planned consumer", matches[0]["summary"])

    def test_shared_validation(self):
        self.path.write_text(self.source)
        shared = self.folder / "components.txt"
        for url in ("javascript:bad", "https://github.com/tuachotu/CyberSuper"):
            shared.write_text(f"## [Example]({url})\nSummary")
            with self.assertRaises(ValueError):
                generate(self.folder, shared)

    def test_duplicate(self):
        self.path.write_text(self.source)
        (self.folder / "second.md").write_text(self.source)
        with self.assertRaisesRegex(ValueError, "duplicate slug"):
            generate(self.folder)


if __name__ == "__main__":
    unittest.main()
