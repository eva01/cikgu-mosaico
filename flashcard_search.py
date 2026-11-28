# /// script
# requires-python = ">=3.10"
# dependencies = ["model2vec==0.11.0"]
# ///
"""Search three example water-cycle flashcards with the bundled English model."""

import argparse
from pathlib import Path

from model2vec import StaticModel

MODEL_DIR = Path(__file__).resolve().parent / "models" / "potion-base-2M"
CARDS = (
    ("What is evaporation?", "Heat from the sun turns liquid water into water vapour."),
    ("What is condensation?", "Water vapour cools into tiny droplets that form clouds."),
    ("What is precipitation?", "Water falls from clouds as rain, snow, or hail."),
)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("query", nargs="?", default="What falls from clouds?")
    args = parser.parse_args()
    if not args.query.strip():
        parser.error("Enter a question to search for.")

    model = StaticModel.from_pretrained(str(MODEL_DIR))
    cards = model.encode([f"{question} {answer}" for question, answer in CARDS])
    query = model.encode([args.query])[0]
    # The bundled model returns unit vectors, so dot products give cosine similarity.
    question, answer = CARDS[int((cards @ query).argmax())]
    print(f"Closest flashcard: {question}")
    print(answer)


if __name__ == "__main__":
    main()
