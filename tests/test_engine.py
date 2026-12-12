import json
import tempfile
import unittest
import wave
from pathlib import Path
from engine.render import score, timestamp, validate_plan


class EngineTests(unittest.TestCase):
    def setUp(self):
        self.plan = json.loads(Path("content/plans/science.en.json").read_text())

    def test_reviewed_plan_and_invalid_timing(self):
        self.assertEqual(validate_plan(self.plan)["lang"], "en")
        self.plan["scenes"][2]["duration"] = 6
        with self.assertRaisesRegex(ValueError, "five seconds"):
            validate_plan(self.plan)

    def test_wrong_language_and_missing_narration_fail(self):
        self.plan["lang"] = "wrong"
        with self.assertRaisesRegex(ValueError, "language"):
            validate_plan(self.plan)
        self.plan["lang"] = "en"
        self.plan["scenes"][0]["narration"] = ""
        with self.assertRaisesRegex(ValueError, "narration"):
            validate_plan(self.plan)

    def test_subtitle_time_and_original_score_length(self):
        self.assertEqual(timestamp(30, True), "00:00:30.000")
        self.assertEqual(timestamp(5), "00:00:05,000")
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "score.wav"
            score(path)
            with wave.open(str(path)) as audio:
                self.assertEqual(audio.getnframes() / audio.getframerate(), 30)
                self.assertNotEqual(set(audio.readframes(24000)), {0})


if __name__ == "__main__":
    unittest.main()
