import io
import json
import subprocess
import sys
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path
from unittest.mock import patch

from engine import doctor

with patch.object(sys, "path", [str(doctor.ROOT / ".github/skills/environment-check/scripts"), *sys.path]):
    import check


class SkillTests(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        root = Path(folder.name)
        self.work = root / "work"
        self.model = self.work / "model.txt"
        self.enterContext(patch.object(check, "ROOT", root))
        self.enterContext(patch.object(doctor, "local_checks", return_value={}))
        self.run_check()

    def run_check(self, *flags):
        with patch.object(sys, "argv", ["check.py", *flags]), redirect_stdout(io.StringIO()), redirect_stderr(io.StringIO()):
            return check.main()

    def test_selection_and_speech_keep_results_without_repeating_service_calls(self):
        speech = doctor.Check("EdgeTTS connectivity", "voice", doctor.READY, "Verified")
        with patch.object(check, "list_models", return_value={"chosen": "Example"}) as models, \
                patch.object(doctor, "speech_check", return_value=speech) as test:
            self.assertEqual(self.run_check("--list-models"), 0)
            self.assertFalse(self.model.exists())
            with self.assertRaises(SystemExit):
                self.run_check("--select-model", "not-listed")
            self.assertFalse(self.model.exists())
            self.assertEqual(self.run_check("--select-model", "chosen"), 0)
            self.assertEqual(self.run_check("--test-speech"), 0)
            self.assertEqual(self.run_check("--confirmed", "app"), 0)
            models.assert_called_once()
            test.assert_called_once()
        self.assertEqual(self.model.read_text(), "chosen\n")
        page = (self.work / "setup.html").read_text()
        self.assertIn('"confirmedModel": "chosen"', page)
        self.assertIn('"edgeTtsConnectivity": "Ready"', page)
        self.assertIn('App sign-in</th><td>—</td><td data-status="Ready"', page)
        self.assertIn('CLI sign-in</th><td>—</td><td data-status="Not checked"', page)

    def test_empty_sdk_list_invalidates_choices_without_overwriting_existing_file(self):
        self.model.write_text("previous\n")
        with patch.object(subprocess, "run") as run:
            run.return_value.stdout = '[{"id":"old"}]'
            self.assertEqual(self.run_check("--list-models"), 0)
            run.return_value.stdout = "[]"
            self.assertEqual(self.run_check("--list-models"), 1)
            with self.assertRaises(SystemExit):
                self.run_check("--select-model", "old")
        self.assertEqual(self.model.read_text(), "previous\n")
        self.assertIn('"sdkModelAccess": "Needs attention"', (self.work / "setup.html").read_text())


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
