# Scene style

Write each chapter the way 3Blue1Brown teaches: the viewer discovers the idea, the video does not announce it.

## Teaching

- Open with the hook question from `plan.md`. Answer it at the aha moment.
- Show a concrete case first. Give the general rule after the viewer has seen it work.
- Teach one concept per chapter. Build each new concept on the previous chapter.
- End the video with a recap chapter that repeats the plan questions with their short answers.

## Narration

- Write as you speak: short sentences, "you" and "we", one idea per sentence.
- One `say` is one visual beat. Play the visual of the beat just before its `say`. Keep each `say` to at most about 30 words.
- `say(text)` speaks the text and shows it as captions, one sentence at a time. Each caption shows while the voice speaks its sentence. The scene continues when the voice stops. Write the full narration in `text`, so the caption shows each word that the voice speaks.
- To move a visual while the voice speaks, give the animations to `say`: `self.say(text, Create(ring))`. They start with the first sentence. When they are longer than the first sentence, they play faster and stop with it.
- Kokoro speaks each sentence separately and sounds flat on very short sentences. Join a sentence of fewer than about 5 words to the sentence next to it.
- The caption is TeX. When the voice reads a word badly, put the word in the `pronounce` map of the scene class: `pronounce = {"ID": "I D"}`. The caption keeps the written word. Write the key as the voice reads the caption: `\texttt{user\_id}` reads as `user id`. Put a map for all scenes in a shared module in `scenes/`.
- Speak each line with `say`, also the title and the recap. Then the caption shows each word that the voice speaks, in every scene. Text on screen, for example a title or a card, does not replace the caption.

## Visuals

- Each colour keeps one meaning for the whole video. Define the colours once at the top of a scene file, or in a shared module in `scenes/`.
- Keep at most 6 active elements on screen. Dim the context (`mob.animate.fade(0.7)`) when focus moves.
- Each motion has a meaning: an object moves because it changes state, place, or owner.
- Keep the bottom caption band free. Keep all content inside the frame.
- Start a chapter with `chapter("N. Title")`. End it with `clear_all()`.

## Code

Each scene file has one `Narrated` subclass, `from common import *`, and `TITLE = "..."` at module level. `TITLE` becomes the chapter name in the final video.

Helpers in [scripts/common.py](scripts/common.py):

- Text: `mono`, `sans`, `tag`.
- Shapes: `Node` (box with title, subtitle and a state tag; `node.to(state, color)` animates the tag), `card`, `folder`, `character`, `lock`, `check`, `cross`, `halo`.
- Scene: `say`, `unsay`, `chapter`, `clear_all`.

Gotcha: to resize about an edge, use `mob.animate.scale_to_fit_width(w, about_edge=LEFT)`. `set_width` ignores `about_edge`.

Examples: [examples/01_title.py](examples/01_title.py) (title with `say`), [examples/02_buckets.py](examples/02_buckets.py) (chapter with `say`, `Node` and `tag`).
