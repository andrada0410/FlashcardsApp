import io
import unittest
from unittest.mock import patch

import app as flask_app
from ai_service import FlashcardGenerationError


class UploadRouteTests(unittest.TestCase):
    def test_returns_service_unavailable_when_both_models_fail(self):
        with (
            patch.object(flask_app, "last_request", {}),
            patch.object(flask_app, "extract_text_from_pdf", return_value="Some text"),
            patch.object(
                flask_app,
                "generate_flashcards",
                side_effect=FlashcardGenerationError("Both models failed"),
            ),
        ):
            response = flask_app.app.test_client().post(
                "/upload",
                data={"file": (io.BytesIO(b"PDF content"), "source.pdf")},
            )

        self.assertEqual(response.status_code, 503)
        self.assertIn("temporarily unavailable", response.get_json()["error"])


if __name__ == "__main__":
    unittest.main()
