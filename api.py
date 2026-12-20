import json
from pathlib import Path
from typing import Literal

from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field

app = FastAPI(title="JanSetu AI API")

from src.public_guard import PublicUsageGuard

app.add_middleware(PublicUsageGuard)
# DEMO ACCESS PROTECTION

import os
import base64
import secrets

from fastapi import Request
from fastapi.responses import Response

@app.middleware("http")
async def protect_demo(request: Request, call_next):
        
    if os.getenv("JANSETU_PUBLIC_ACCESS") == "1":

        return await call_next(request)

    protected = (
        os.getenv("RENDER") == "true"
        or os.getenv("DEMO_ACCESS_REQUIRED") == "1"
    )

    if not protected:
        return await call_next(request)

    username = os.getenv("DEMO_USERNAME")
    password = os.getenv("DEMO_PASSWORD")

    if not username or not password:
        return Response(
            "Demo access is not configured.",
            status_code=503
        )

    authorization = request.headers.get(
        "Authorization", ""
    )

    try:
        scheme, encoded = authorization.split(" ", 1)

        if scheme.lower() == "basic":

            decoded = base64.b64decode(
                encoded,
                validate=True
            )

            user, separator, pwd = decoded.partition(b":")

            user_valid = secrets.compare_digest(
                user, username.encode("utf-8")
            )

            password_valid = secrets.compare_digest(
                pwd, password.encode("utf-8")
            )

            if separator and user_valid and password_valid:
                return await call_next(request)

    except ValueError:
        pass

    return Response(
        "Authentication required.",
        status_code=401,
        headers={
            "WWW-Authenticate": 'Basic realm="JanSetu AI Demo"',
            "Cache-Control": "no-store"
        }
    )

BASE_DIR = Path(__file__).resolve().parent


# HEALTH CHECK

@app.get("/api/health")
def health_check():

    return {
        "project": "JanSetu AI",
        "status": "Backend server is running"
    }


# SCHEME DATABASE

@app.get("/api/schemes")
def get_schemes():

    file_path = BASE_DIR / "data" / "schemes.json"

    with open(file_path, "r", encoding="utf-8") as file:
        schemes = json.load(file)

    return {
        "total": len(schemes),
        "schemes": schemes
    }


# CHATBOT REQUEST

class ChatMessage(BaseModel):

    role: Literal["user", "assistant"]
    content: str = Field(max_length=6000)


class ChatRequest(BaseModel):

    message: str = Field(min_length=1, max_length=1500)

    language: Literal[
        "English",
        "Hindi",
        "Marathi"
    ] = "English"

    history: list[ChatMessage] = Field(
        default_factory=list,
        max_length=12
    )


# GEMINI AI CHATBOT

@app.post("/api/chat")
def chatbot(request: ChatRequest):

    try:

        from src.chatbot import chat_general

        history = [
            message.model_dump()
            for message in request.history
        ]

        answer = chat_general(
            request.message,
            request.language,
            history
        )

        return {
            "answer": answer
        }

    except Exception:

        raise HTTPException(
            status_code=503,
            detail="AI service unavailable. Please try again."
        )

# ELIGIBILITY REQUEST

class EligibilityRequest(BaseModel):

    age: int = Field(ge=1, le=120)

    income: int | None = Field(
        default=None,
        ge=0
    )

    state: str

    occupation: str

    interests: list[str] = Field(
        default_factory=list,
        max_length=15
    )


# ELIGIBILITY API

@app.post("/api/eligibility")
def eligibility(request: EligibilityRequest):

    from src.matcher import recommend_schemes

    if request.state != "Maharashtra":

        return {
            "supported": False,
            "total": 0,
            "recommendations": [],
            "message": "Currently supporting Maharashtra only."
        }

    profile = request.model_dump()

    recommendations = recommend_schemes(profile)

    return {
        "supported": True,
        "total": len(recommendations),
        "recommendations": recommendations
    }

# TEXT TO SPEECH REQUEST

class TTSRequest(BaseModel):

    text: str = Field(
        min_length=1,
        max_length=6000
    )

    language: Literal[
        "English",
        "Hindi",
        "Marathi"
    ] = "English"


# TEXT TO SPEECH API

@app.post("/api/tts")
def generate_audio(request: TTSRequest):

    from fastapi.responses import Response
    from src.tts_helper import text_to_speech

    try:

        audio = text_to_speech(
            request.text,
            request.language
        )

        return Response(
            content=audio,
            media_type="audio/mpeg"
        )

    except ValueError:

        raise HTTPException(
            status_code=400,
            detail="No readable text available."
        )

    except Exception:

        raise HTTPException(
            status_code=503,
            detail="Audio service unavailable."
        )
# SPEECH TO TEXT API

from fastapi import Request


@app.post("/api/stt")
async def transcribe_audio(
    request: Request,
    language: Literal["English", "Hindi", "Marathi"] = "English"
):

    from src.voice_helper import speech_to_text
    from starlette.concurrency import run_in_threadpool

    audio = bytearray()

    async for chunk in request.stream():

        audio.extend(chunk)

        if len(audio) > 5 * 1024 * 1024:

            raise HTTPException(
                status_code=413,
                detail="Audio recording is too large."
            )

    if (
        len(audio) < 12
        or audio[:4] != b"RIFF"
        or audio[8:12] != b"WAVE"
    ):

        raise HTTPException(
            status_code=400,
            detail="Please provide WAV audio."
        )

    try:

        transcript = await run_in_threadpool(
            speech_to_text,
            bytes(audio),
            language
        )

        return {
            "transcript": transcript
        }

    except ValueError:

        raise HTTPException(
            status_code=400,
            detail="No clear speech detected."
        )

    except Exception:

        raise HTTPException(
            status_code=503,
            detail="Voice service unavailable."
        )

# PDF CHECKLIST REQUEST

class ChecklistRequest(BaseModel):

    scheme_id: int

    checked_documents: list[int] = Field(
        default_factory=list,
        max_length=100
    )


# PDF DOWNLOAD API

@app.post("/api/checklist-pdf")
def download_checklist(request: ChecklistRequest):

    from src.checklist_pdf import create_checklist_pdf
    from fastapi.responses import Response

    schemes = get_schemes()["schemes"]

    scheme = next(
        (
            item for item in schemes
            if item["id"] == request.scheme_id
        ),
        None
    )

    if scheme is None:

        raise HTTPException(
            status_code=404,
            detail="Scheme not found"
        )

    if any(
        index < 0 or index >= len(scheme.get("documents", []))
        for index in request.checked_documents
    ):

        raise HTTPException(
            status_code=400,
            detail="Invalid document selection"
        )

    pdf_data = create_checklist_pdf(
        scheme,
        request.checked_documents
    )

    return Response(

        content=pdf_data,

        media_type="application/pdf",

        headers={
            "Content-Disposition":
            'attachment; filename="JanSetu_AI_Checklist.pdf"'
        }

    )


# FRONTEND CONNECTION

app.mount(
    "/",
    StaticFiles(
        directory=BASE_DIR / "frontend",
        html=True
    ),
    name="frontend"
)