from pathlib import Path
import json
import os
import subprocess
import tempfile
import unittest


class TestOfficialLauncher(unittest.TestCase):
    def test_forwards_arguments_environment_and_exit_status(self):
        launcher = Path(__file__).with_name("codex").resolve()
        with tempfile.TemporaryDirectory() as home:
            official = Path(home) / ".local/bin/codex"
            official.parent.mkdir(parents=True)
            official.write_text(
                "#!/usr/bin/env python3\n"
                "import json, os, sys\n"
                "print(json.dumps([sys.argv[1:], os.environ['HERDR_PANE_ID']]))\n"
                "sys.exit(23)\n"
            )
            official.chmod(0o755)
            env = {**os.environ, "HOME": home, "HERDR_ENV": "1", "HERDR_PANE_ID": "w1:p2"}
            for args in ([], ["resume", "session id"], ["exec", "literal $PATH", ""]):
                with self.subTest(args=args):
                    result = subprocess.run([launcher, *args], env=env, capture_output=True, text=True)
                    self.assertEqual(result.returncode, 23, result.stderr)
                    self.assertEqual(json.loads(result.stdout), [args, "w1:p2"])

    def test_rejects_circular_install(self):
        launcher = Path(__file__).with_name("codex").resolve()
        with tempfile.TemporaryDirectory() as home:
            official = Path(home) / ".local/bin/codex"
            official.parent.mkdir(parents=True)
            official.symlink_to(launcher)
            result = subprocess.run([launcher], env={**os.environ, "HOME": home},
                                    capture_output=True, text=True, timeout=5)
            self.assertEqual(result.returncode, 126)
            self.assertIn("official standalone Codex", result.stderr)


if __name__ == "__main__":
    unittest.main()
