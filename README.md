# Cikgu Mosaico

**Prototype preview** of a handheld flashcard kit for primary-school learners. The first lesson is a ten-card English deck about the water cycle for Year 4 Science.

[View the Mosaico Learning Companion presentation (PDF, 6 slides)](docs/mosaico-learning-companion.pdf)

| Question | After tapping **Reveal answer** |
| --- | --- |
| ![Card 3 asks “What is condensation?”](assets/condensation-question.png) | ![Card 3 explains that cooling water vapour forms tiny drops and clouds.](assets/condensation-answer.png) |

Tap **Listen** to hear whichever side is showing. **Stop** ends playback and keeps your place. The arrows move through the deck. A browser on Brev runs the Cikgu ILMU lesson and streams these views to the board over Wi-Fi. [Full Mosaico screen](assets/water-cycle.png)

**Ask Cikgu** is in testing. The learner holds the board’s AI button to record a question, reviews the transcript, and chooses **Send** or **Record again**. Spoken replies are still being tested end to end.

## Try flashcard search on your computer

This desktop demo searches three sample flashcards about evaporation, condensation, and precipitation. It uses the bundled English `potion-base-2M` model to compare your question with each card and print the closest match. [Upstream model and license](https://huggingface.co/minishlab/potion-base-2M/tree/389b9f64be5aa4ae7a6bc6fe95ef20ce485ae5da)

From the repo folder, run this with `uv`. The first run installs the Python dependencies. After that, you can run it offline.

```sh
uv run flashcard_search.py "What falls from clouds?"
```

```text
Closest flashcard: What is precipitation?
Water falls from clouds as rain, snow, or hail.
```
