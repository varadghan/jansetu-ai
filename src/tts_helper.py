from gtts import gTTS
from io import BytesIO
import re


LANGUAGE_CODES = {
    "English": "en",
    "Hindi": "hi",
    "Marathi": "mr"
}


def clean_text(text):

    # Remove Markdown links
    text = re.sub(
        r"\[([^\]]+)\]\([^)]+\)",
        r"\1",
        text
    )

    # Remove website URLs
    text = re.sub(
        r"https?://\S+",
        "",
        text
    )

    # Remove Markdown symbols
    text = re.sub(
        r"[*#_`]",
        "",
        text
    )

    return text.strip()


def text_to_speech(text, language="English"):

    if not text or not text.strip():

        raise ValueError("No text available.")

    language_code = LANGUAGE_CODES.get(
        language,
        "en"
    )

    spoken_text = clean_text(text)

    if not spoken_text:

        raise ValueError("No readable text available.")

    audio_file = BytesIO()

    speech = gTTS(
        text=spoken_text,
        lang=language_code,
        slow=False,
        timeout=20
    )

    speech.write_to_fp(audio_file)

    return audio_file.getvalue()