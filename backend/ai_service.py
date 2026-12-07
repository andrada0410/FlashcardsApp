import os
import json
import logging
import re
from dotenv import load_dotenv
from google import genai
from google.genai import types
from langdetect import detect

load_dotenv()

logger = logging.getLogger(__name__)

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY"),
    http_options=types.HttpOptions(api_version="v1beta"),
)

PRIMARY_MODEL = os.getenv("GEMINI_MODEL")
FALLBACK_MODEL = os.getenv("GEMINI_FALLBACK_MODEL")

if not PRIMARY_MODEL or not FALLBACK_MODEL:
    raise RuntimeError("GEMINI_MODEL and GEMINI_FALLBACK_MODEL must be set in the environment.")


class FlashcardGenerationError(RuntimeError):
    pass


def _generate_with_model(model, prompt, config):
    response = client.models.generate_content(
        model=model,
        contents=prompt,
        config=config,
    )
    content = response.text.strip()
    content = re.sub(r"```json|```", "", content).strip()
    return json.loads(content)


def generate_flashcards(text, card_count=15):
    # detect language
    try:
        lang = detect(text)
    except:
        lang = "en"

    prompt = f"""
    You are a strict flashcard generator.

    Create exactly {card_count} flashcards from the text below.

    Keep questions simple and clear.
    Keep answers short and precise.
    
    TEXT LANGUAGE: {lang}

    TEXT:
    {text[:2000]}
    
    Return only a JSON array. Each item must have "question" and "answer" fields.
    """

    config = types.GenerateContentConfig(
        response_mime_type="application/json",
        response_schema=types.Schema(
            type=types.Type.ARRAY,
            items=types.Schema(
                type=types.Type.OBJECT,
                properties={
                    "question": types.Schema(type=types.Type.STRING),
                    "answer": types.Schema(type=types.Type.STRING),
                },
                required=["question", "answer"],
            ),
        ),
    )

    try:
        return _generate_with_model(PRIMARY_MODEL, prompt, config)
    except Exception:
        logger.warning(
            "Primary Gemini model %s failed; trying fallback model %s",
            PRIMARY_MODEL,
            FALLBACK_MODEL,
            exc_info=True,
        )

    if FALLBACK_MODEL == PRIMARY_MODEL:
        raise FlashcardGenerationError(
            "The primary and fallback Gemini models are identical."
        )

    try:
        return _generate_with_model(FALLBACK_MODEL, prompt, config)
    except Exception as error:
        raise FlashcardGenerationError(
            "Flashcard generation failed with both Gemini models."
        ) from error