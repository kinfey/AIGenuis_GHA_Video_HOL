import json
import shutil
import unittest
import wave
from pathlib import Path
from unittest.mock import patch
from uuid import uuid4

from engine.recap import assemble, chapter_lines
from engine.shotlist import build
from engine.render import render, run, score, timestamp, validate_plan, verify_render


class EngineTests(unittest.TestCase):
    def setUp(self):
        self.plan = json.loads(Path("content/plans/science.en.json").read_text())
        self.out = Path("work") / f"engine-test-{uuid4()}"
        self.out.mkdir(parents=True)
        self.addCleanup(shutil.rmtree, self.out)

    def test_reviewed_plan_and_invalid_timing(self):
        self.assertEqual(validate_plan(self.plan)["lang"], "en")
        self.plan["scenes"][2]["duration"] = 6
        with self.assertRaisesRegex(ValueError, "five seconds"):
            validate_plan(self.plan)

    def test_shot_list_previews_revisions_without_speech_or_rendering(self):
        draft = self.out / "draft.json"
        with patch("engine.render.speech") as speech, patch("engine.render.render") as render_video:
            for line in ("Our first draft.", "Revised <flight> & orbit."):
                self.plan["scenes"][0]["narration"] = line
                draft.write_text(json.dumps(self.plan), encoding="utf-8")
                build(draft)
            speech.assert_not_called()
            render_video.assert_not_called()
        page = (self.out / "preview/shots.html").read_text(encoding="utf-8")
        self.assertEqual(page.count("<button data-time="), 6)
        self.assertIn("Revised &lt;flight&gt; &amp; orbit.", page)
        self.assertNotIn("Our first draft.", page)
        self.assertNotIn("<video ", page)
        shutil.copy("docs/media/science.en.json", self.out)
        with self.assertRaisesRegex(ValueError, "does not match the reviewed plan"):
            build(draft, self.out)
        self.assertFalse((self.out / "delivery.html").exists())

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
        path = self.out / "score.wav"
        score(path)
        with wave.open(str(path)) as audio:
            self.assertEqual(audio.getnframes() / audio.getframerate(), 30)
            self.assertNotEqual(set(audio.readframes(24000)), {0})

    def test_participant_composition_is_isolated_and_preserves_reviewed_copy(self):
        self.plan["scenes"][0]["narration"] = "A revised opening."
        with patch("engine.render.composition") as compose:
            render(self.plan, prepare_only=True, output_dir=self.out)
            compose.assert_called_once_with(self.plan, self.out.resolve() / "compositions/science.en")
            with self.assertRaisesRegex(ValueError, "published examples"):
                render(self.plan, prepare_only=True, output_dir=Path("docs/media"))
        shutil.copy("docs/media/science.en.json", self.out)
        with self.assertRaisesRegex(ValueError, "reviewed plan"):
            verify_render(self.plan, self.out)

    def test_recap_rejects_subtitle_drift(self):
        for ext in ("srt", "vtt"):
            shutil.copy(f"docs/media/science.en.{ext}", self.out)
        vtt = self.out / "science.en.vtt"
        vtt.write_text(vtt.read_text().replace("00:00:30.000", "00:00:30.001"))
        with self.assertRaisesRegex(ValueError, "matching"):
            chapter_lines(self.out / "science.en.mp4")

    @unittest.skipUnless(shutil.which("ffmpeg") and shutil.which("ffprobe"), "requires FFmpeg")
    def test_participant_render_uses_reviewed_narration_and_verifies_delivery_offline(self):
        example = Path("docs/media/science.en.mp4")
        self.plan["scenes"][2]["narration"] = "We coast."

        async def fixture_voice(plan, folder):
            self.assertEqual(plan["scenes"][2]["narration"], "We coast.")
            run(["ffmpeg", "-v", "error", "-i", example, "-t", "30", "-vn", folder / "voice.wav"])

        def fixture_frames(command):
            if command[1] == "render":
                shutil.copy(example, command[4])
            else:
                run(command)

        with patch("engine.render.composition"), patch("engine.render.speech", fixture_voice), \
                patch("engine.render.run", fixture_frames):
            render(self.plan, output_dir=self.out)
        self.assertEqual(chapter_lines(self.out / "science.en.mp4")[2], "We coast.")
        with (self.out / "science.en.mp4").open("ab") as stream:
            stream.write(b"changed")
        with self.assertRaisesRegex(ValueError, "render metadata"):
            verify_render(self.plan, self.out)

    @unittest.skipUnless(shutil.which("ffmpeg") and shutil.which("ffprobe"), "requires FFmpeg")
    def test_recap_joins_real_chapters_and_renumbers_both_caption_tracks(self):
        first, second = (Path(f"docs/media/{project}.en.mp4") for project in ("science", "cinematic"))
        assemble(first, second, self.out)
        for ext, sep in (("srt", ","), ("vtt", ".")):
            text = (self.out / f"recap.{ext}").read_text()
            self.assertEqual(text.count(" --> "), 12)
            self.assertIn(f"\n7\n00:00:30{sep}000 --> 00:00:35{sep}000\n{chapter_lines(second)[0]}", text)
            self.assertIn(f"00:01:00{sep}000\n{chapter_lines(second)[-1]}", text)


if __name__ == "__main__":
    unittest.main()
