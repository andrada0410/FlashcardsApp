import unittest
from types import SimpleNamespace
from unittest.mock import patch

import ai_service


class GenerateFlashcardsTests(unittest.TestCase):
    @patch("ai_service.detect", return_value="en")
    @patch("ai_service.client.models.generate_content")
    def test_uses_fallback_when_primary_model_fails(self, generate_content, _detect):
        generate_content.side_effect = [
            RuntimeError("primary unavailable"),
            SimpleNamespace(text='[{"question":"Q","answer":"A"}]'),
        ]

        with (
            patch.object(ai_service, "PRIMARY_MODEL", "primary"),
            patch.object(ai_service, "FALLBACK_MODEL", "fallback"),
        ):
            result = ai_service.generate_flashcards("Some text")

        self.assertEqual(result, [{"question": "Q", "answer": "A"}])
        self.assertEqual(
            [call.kwargs["model"] for call in generate_content.call_args_list],
            ["primary", "fallback"],
        )

    @patch("ai_service.detect", return_value="en")
    @patch("ai_service.client.models.generate_content", side_effect=RuntimeError("unavailable"))
    def test_raises_when_both_models_fail(self, _generate_content, _detect):
        with (
            patch.object(ai_service, "PRIMARY_MODEL", "primary"),
            patch.object(ai_service, "FALLBACK_MODEL", "fallback"),
        ):
            with self.assertRaises(ai_service.FlashcardGenerationError):
                ai_service.generate_flashcards("Some text")


if __name__ == "__main__":
    unittest.main()
