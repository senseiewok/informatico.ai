"""The quizzes on ES.20, ES.21 and ES.22 mark the right option. The helper that builds them fixes the position of the answer, so a
wrong order there once marked the wrong option as correct."""
from __future__ import annotations

import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))

from folios.learning_tools_remaining import LEARNING_TOOLS_REMAINING  # noqa: E402

RIGHT = {
    "bigger-cooler-cools-less": ("Un cambio posterior en la fórmula",),
    "satellite-that-never-set": ("Baja de 0 a 90 grados bajo cero.", "Porque la fórmula del paquete da ángulos positivos grandes", "Un receptor en tierra midió su señal."),
    "air-pressure-rises-as-you-climb": ("Un lugar alto, como Colorado", "Un pueblo de montaña con presión conocida.", "Que quizá otra cosa del modelo tampoco cuadra."),
}


def _marked(node) -> list[str]:
    if isinstance(node, dict):
        own = [node["label_es"]] if node.get("correct") is True else []
        return own + [x for v in node.values() for x in _marked(v)]
    if isinstance(node, list):
        return [x for v in node for x in _marked(v)]
    return []


class EssayQuizAnswerTests(unittest.TestCase):
    def test_the_right_option_is_marked(self) -> None:
        for slug, starts in RIGHT.items():
            marked = _marked(LEARNING_TOOLS_REMAINING[slug])
            self.assertEqual(len(marked), 4, slug)
            for start in starts:
                self.assertTrue(any(m.startswith(start) for m in marked), (slug, start, marked))


if __name__ == "__main__":
    unittest.main()
