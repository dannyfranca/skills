import os
import subprocess
import sys
from pathlib import Path

import pytest
from manim import RIGHT, Circle, FadeIn, Square

import common
import tts
from conftest import Recorder


def test_next_visual_waits_until_the_line_is_spoken(run):
    class Lesson(Recorder):
        def construct(self):
            self.play(FadeIn(Square()))
            self.say("Start with a square.")
            self.mark("circle")
            self.play(FadeIn(Circle()))
            self.say("Now add a circle.")

    scene = run(Lesson)

    assert scene.sounds[0] == (pytest.approx(1.0), "Start with a square.")
    assert scene.marks["circle"] >= 3.0


def test_animations_given_to_say_play_under_the_line(run):
    class Lesson(Recorder):
        def construct(self):
            self.square = Square()
            self.add(self.square)
            self.say("The square moves right.", self.square.animate(run_time=1.5).shift(RIGHT * 2))
            self.mark("end")

    scene = run(Lesson)

    assert scene.sounds == [(pytest.approx(0.0), "The square moves right.")]
    assert scene.plays[0] == (pytest.approx(0.0), pytest.approx(1.5))
    assert scene.square.get_center()[0] == pytest.approx(2.0)
    assert 2.0 <= scene.marks["end"] < 3.0


def test_an_animation_longer_than_its_sentence_ends_with_the_sentence(run):
    class Lesson(Recorder):
        def construct(self):
            self.square = Square()
            self.add(self.square)
            self.say("The square moves right. Then it stops.", self.square.animate(run_time=4).shift(RIGHT * 2))

    scene = run(Lesson)

    assert scene.plays[0] == (pytest.approx(0.0), pytest.approx(2.0))
    assert scene.square.get_center()[0] == pytest.approx(2.0)
    assert scene.sounds[1] == (pytest.approx(2.25), "Then it stops.")


def caption_at(scene, time):
    return next(captions for start, captions in scene.frames if start == pytest.approx(time))


def test_each_sentence_is_a_caption_shown_while_the_voice_speaks_it(run):
    class Lesson(Recorder):
        def construct(self):
            self.say(r"Open \texttt{app.cfg} first, e.g. with vim. Is it there? Yes!\\ Now we edit $x. y$ in it.")

    scene = run(Lesson)

    spoken = [line for _, line in scene.sounds]
    assert spoken == [
        "Open app.cfg first, e.g. with vim.",
        "Is it there?",
        "Yes!",
        "Now we edit x. y in it.",
    ]
    captions = [caption_at(scene, start) for start, _ in scene.sounds]
    assert captions == [
        [r"Open \texttt{app.cfg} first, e.g. with vim."],
        ["Is it there?"],
        ["Yes!"],
        [r"Now we edit $x. y$ in it."],
    ]
    starts = [start for start, _ in scene.sounds]
    for (start, line), next_start in zip(scene.sounds, starts[1:]):
        assert next_start >= start + len(line.split()) * 0.5


@pytest.mark.parametrize("tex, expected", [
    ("Use e.g. CSV files. Then read a row.", ["Use e.g. CSV files.", "Then read a row."]),
    ("Ask Dr. Smith. He knows.", ["Ask Dr. Smith.", "He knows."]),
    ("The range is $$1, 2, ... , n$$. Now go.", ["The range is $$1, 2, ... , n$$.", "Now go."]),
    (r"See \[a. B\] here. Next.", [r"See \[a. B\] here.", "Next."]),
    (r"First.\\[0.2em] Next.", ["First.", "Next."]),
    (r"First.\\ [0.2em] Next.", ["First.", "Next."]),
])
def test_sentence_split_keeps_abbreviations_math_and_line_breaks_out_of_captions(tex, expected):
    assert common.sentences(tex) == expected


def test_captions_off_keeps_the_timing_and_shows_no_caption(run, monkeypatch):
    class Lesson(Recorder):
        def construct(self):
            square = Square()
            self.say("Here is a square. It moves.", square.animate(run_time=2).shift(RIGHT))
            self.say("Done.")
            self.unsay()
            self.mark("end")

    with_captions = run(Lesson)
    monkeypatch.setattr(common, "CAPTIONS", False)
    without_captions = run(Lesson)

    assert without_captions.sounds == with_captions.sounds
    assert without_captions.marks == with_captions.marks
    assert all(captions == [] for _, captions in without_captions.frames)


def test_pronunciation_map_changes_only_the_voice(run):
    class Lesson(Recorder):
        pronounce = {"ID": "I D", "CSV": "C S V"}

        def construct(self):
            self.say("Import the CSV.")
            self.say(r"Each \texttt{ID} maps to a CSV row. IDEA and IDs stay.")

    scene = run(Lesson)

    assert [line for _, line in scene.sounds] == [
        "Import the C S V.",
        "Each I D maps to a C S V row.",
        "IDEA and IDs stay.",
    ]
    assert caption_at(scene, scene.sounds[1][0]) == [r"Each \texttt{ID} maps to a CSV row."]


EXAMPLES = sorted((Path(__file__).parents[1] / "examples").glob("*.py"))


@pytest.mark.skipif(not (tts.HOME / "kokoro" / "kokoro-v1.0.onnx").exists(), reason="needs the Kokoro model")
@pytest.mark.parametrize("example", EXAMPLES, ids=lambda p: p.stem)
def test_example_scene_renders_with_the_real_voice(example, tmp_path):
    result = subprocess.run(
        [Path(sys.executable).parent / "manim", "--dry_run", "--media_dir", tmp_path, example, "-a"],
        env={**os.environ, "PYTHONPATH": str(Path(common.__file__).parent)},
        capture_output=True, text=True,
    )
    assert result.returncode == 0, result.stderr[-2000:]


def test_a_decision_speaks_the_problem_then_the_answer_then_the_trade_off_and_leaves_the_chapter_clean(run):
    class Lesson(Recorder):
        def construct(self):
            self.decision(
                12, "#1803", "A wide title " * 12, Square(side_length=9),
                problem="Each Job needs a name.",
                answer=("one field", "One field holds the name."),
                trade_off=("the trial changes", "The trial must accept the new name."),
            )
            self.left = [part for m in self.mobjects for part in m.family_members_with_points()]

    scene = run(Lesson)

    assert [text for _, text in scene.sounds] == [
        "Each Job needs a name.", "One field holds the name.", "The trial must accept the new name.",
    ]
    assert scene.left == []
