import tempfile, unittest
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
import twinprompt

class TwinPromptTests(unittest.TestCase):
    def test_writes_three_files(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = twinprompt.save_pair(Path(tmp), "summarize", "Be brief", "Be verbose", "brief won on the fixture")
            self.assertTrue((folder / "winner.md").exists())
            self.assertTrue((folder / "loser.md").exists())
            self.assertIn("brief won", (folder / "diff.md").read_text(encoding="utf-8"))

    def test_identical_prompts_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            with self.assertRaises(ValueError):
                twinprompt.save_pair(Path(tmp), "task", "same", "same", "diff")

    def test_second_save_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            twinprompt.save_pair(root, "task", "a", "b", "diff")
            with self.assertRaises(FileExistsError):
                twinprompt.save_pair(root, "task", "a2", "b2", "diff2")

    def test_blank_diff_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            with self.assertRaises(ValueError):
                twinprompt.save_pair(Path(tmp), "task", "a", "b", " ")

if __name__ == "__main__":
    unittest.main()
