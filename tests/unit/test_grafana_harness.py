from __future__ import annotations

import os
import subprocess
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HELPER = ROOT / "tests/grafana/wait-for-grafana.sh"
TIMEOUT_VARIABLE = "HIROBA_GRAFANA_STARTUP_TIMEOUT_SECONDS"


class GrafanaHarnessTests(unittest.TestCase):
    def run_helper(self, *, mode="fail", timeout=None):
        self.assertTrue(HELPER.is_file(), f"missing Grafana wait helper: {HELPER}")
        with tempfile.TemporaryDirectory() as temporary:
            work = Path(temporary)
            bin_dir = work / "bin"
            bin_dir.mkdir()
            count = work / "curl-count"
            curl = bin_dir / "curl"
            curl.write_text("""#!/usr/bin/env bash
set -euo pipefail
current=0
if [[ -f "$FAKE_COUNT" ]]; then current=$(cat "$FAKE_COUNT"); fi
current=$((current + 1))
printf '%s' "$current" > "$FAKE_COUNT"
if [[ "${FAKE_CURL_MODE:-fail}" == succeed && "$current" -ge 3 ]]; then exit 0; fi
exit 1
""")
            curl.chmod(0o755)
            sleep = bin_dir / "sleep"
            sleep.write_text("#!/usr/bin/env bash\nexit 0\n")
            sleep.chmod(0o755)
            env = os.environ.copy()
            env.pop(TIMEOUT_VARIABLE, None)
            env.update({
                "PATH": f"{bin_dir}:/usr/bin:/bin",
                "FAKE_COUNT": str(count),
                "FAKE_CURL_MODE": mode,
            })
            if timeout is not None:
                env[TIMEOUT_VARIABLE] = timeout
            result = subprocess.run(
                ["bash", str(HELPER), "http://127.0.0.1:3000"],
                env=env,
                text=True,
                capture_output=True,
                check=False,
                timeout=10,
            )
            attempts = int(count.read_text()) if count.is_file() else 0
            return result, attempts

    def test_health_success_before_deadline(self):
        result, attempts = self.run_helper(mode="succeed")
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertEqual(3, attempts)

    def test_timeout_override_is_bounded_and_diagnostic(self):
        result, attempts = self.run_helper(timeout="2")
        self.assertEqual(1, result.returncode, result.stdout + result.stderr)
        self.assertEqual(2, attempts)
        self.assertIn("2 seconds", result.stderr)

    def test_default_timeout_remains_ninety(self):
        result, attempts = self.run_helper()
        self.assertEqual(1, result.returncode, result.stdout + result.stderr)
        self.assertEqual(90, attempts)
        self.assertIn("90 seconds", result.stderr)

    def test_invalid_timeouts_fail_before_polling(self):
        for value in ("0", "-1", "1.5", "not-a-number"):
            with self.subTest(value=value):
                result, attempts = self.run_helper(timeout=value)
                self.assertEqual(2, result.returncode, result.stdout + result.stderr)
                self.assertIn("positive integer", result.stderr)
                self.assertEqual(0, attempts)


if __name__ == "__main__":
    unittest.main()
