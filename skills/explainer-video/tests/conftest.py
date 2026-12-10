import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))

import common
from manim import tempconfig

SECONDS_PER_WORD = 0.5


def fake_speak(text):
    return text, len(text.split()) * SECONDS_PER_WORD


class Recorder(common.Narrated):
    """Records the audio track and the captions that each play leaves on screen.
    The fake voice gives each sentence as its own sound path."""

    def setup(self):
        self.sounds = []
        self.frames = []
        self.plays = []
        self.marks = {}

    def add_sound(self, sound_file, time_offset=0, gain=None, **kwargs):
        self.sounds.append((self.time, sound_file))

    def play(self, *args, **kwargs):
        start = self.time
        super().play(*args, **kwargs)
        self.frames.append((start, self.captions_on_screen()))
        self.plays.append((start, self.time))

    def captions_on_screen(self):
        return [m.tex_string for m in self.mobjects if isinstance(m, common.Tex)]

    def mark(self, name):
        self.marks[name] = self.time


@pytest.fixture(scope="session")
def media_dir(tmp_path_factory):
    return tmp_path_factory.mktemp("media")


@pytest.fixture
def run(media_dir, monkeypatch):
    monkeypatch.setattr(common, "speak", fake_speak)

    def run(scene_class):
        with tempconfig({"dry_run": True, "media_dir": str(media_dir), "disable_caching": True}):
            scene = scene_class()
            scene.render()
        return scene

    return run
