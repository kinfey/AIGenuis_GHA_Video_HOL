import io
import json
import subprocess
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import patch

from engine import doctor


class DoctorTests(unittest.TestCase):
    def test_missing_tools_still_produce_offline_report_and_boolean_evidence(self):
        output = io.StringIO()
        with patch.object(doctor.shutil, "which", return_value=None), \
                patch.object(doctor, "browser_version", return_value=None), \
                patch.object(doctor.subprocess, "run") as run, \
                patch.object(doctor.sys, "argv", ["doctor.py", "--html"]), \
                patch.object(Path, "mkdir"), patch.object(Path, "write_text", autospec=True) as write, \
                redirect_stdout(output):
            self.assertEqual(doctor.main(), 1)
        run.assert_not_called()
        evidence, _ = json.JSONDecoder().raw_decode(output.getvalue())
        self.assertFalse(evidence["node"])
        self.assertFalse(evidence["node>=22.19"])
        path, page = write.call_args.args
        self.assertEqual(path, doctor.ROOT / "work/setup.html")
        self.assertIn('Node.js ≥22.19</th><td>—</td><td data-status="Missing"', page)
        self.assertIn('SDK model access</th><td>—</td><td data-status="Not checked"', page)
        self.assertIn('Recorded environment check', page)
        self.assertIn('"node": false', page)
        self.assertIn('"edgeTtsConnectivity": "Not checked"', page)

    def test_speech_check_requires_audible_audio(self):
        checks = {key: doctor.Check(key, "1", doctor.READY, "") for key in ("edge_tts", "ffmpeg")}
        with patch("edge_tts.Communicate.save"), patch("engine.render.verify_audio") as verify:
            verify.side_effect = ValueError("silent")
            self.assertEqual(doctor.speech_check(checks).status, doctor.ATTENTION)
            verify.side_effect = None
            self.assertEqual(doctor.speech_check(checks).status, doctor.READY)
        self.assertEqual(verify.call_count, 2)

    def test_failed_command_and_old_node_do_not_block_other_checks(self):
        def version(path, flag):
            if path == "ffprobe":
                raise subprocess.TimeoutExpired(path, 6)
            return "22.18.0" if path == "node" else "1.2.3"

        with patch.object(doctor.shutil, "which", side_effect=lambda name: name), \
                patch.object(doctor, "browser_version", return_value="124.0"), \
                patch.object(doctor, "command_version", side_effect=version):
            checks = doctor.local_checks()
        self.assertEqual(checks["node"].status, doctor.ATTENTION)
        self.assertEqual(checks["ffprobe"].status, doctor.ATTENTION)
        self.assertEqual(checks["copilot"].status, doctor.READY)

    def test_installed_package_version_is_escaped_and_checked(self):
        with patch.object(doctor, "npm_version", return_value="<script>"), \
                patch.object(doctor.shutil, "which", return_value=None), \
                patch.object(doctor, "browser_version", return_value=None):
            checks = doctor.local_checks()
        self.assertEqual(checks["hyperframes"].status, doctor.ATTENTION)
        page = doctor.report(checks)
        self.assertIn("&lt;script&gt;", page)
        self.assertNotIn("<script>", page)
