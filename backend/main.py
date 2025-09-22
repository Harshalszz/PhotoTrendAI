import os
import shutil
import tempfile
from typing import Optional

from dotenv import load_dotenv
from fastapi import FastAPI, File, Form, HTTPException, UploadFile
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import replicate

from .model_router import build_prompt

load_dotenv()

ALLOWED_ORIGIN = os.environ.get("FRONTEND_ORIGIN", "http://localhost:4200")

app = FastAPI(title="AI Photo Studio", version="0.1.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=[ALLOWED_ORIGIN],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class GenerateResponse(BaseModel):
    url: str


@app.post("/generate", response_model=GenerateResponse)
async def generate_image(
    file: UploadFile = File(...),
    trend: str = Form(...),
):
    if not file.content_type or not file.content_type.startswith("image/"):
        raise HTTPException(status_code=400, detail="Please upload a valid image file.")

    replicate_api_token = os.environ.get("REPLICATE_API_TOKEN")
    if not replicate_api_token:
        raise HTTPException(status_code=500, detail="REPLICATE_API_TOKEN is not set.")

    prompt, model_id = build_prompt(trend)

    temp_dir = tempfile.mkdtemp(prefix="photo_studio_")
    input_path = os.path.join(temp_dir, file.filename or "input.png")

    try:
        with open(input_path, "wb") as out_file:
            contents = await file.read()
            out_file.write(contents)

        client = replicate.Client(api_token=replicate_api_token)

        # Many Replicate image models support img2img via input parameters like 'image' or 'input_image'.
        # We use SDXL-like interface as a default fallback.
        model = os.environ.get("REPLICATE_MODEL_ID", model_id)
        input_payload = {
            "prompt": prompt,
            "image": open(input_path, "rb"),
        }

        try:
            output = client.run(model + ":predict", input=input_payload)  # type: ignore[operator]
        except Exception:
            # fallback to base model invocation style
            output = client.run(model, input=input_payload)

        if not output:
            raise HTTPException(status_code=502, detail="Replicate returned no output.")

        # Replicate responses are typically list of URLs
        if isinstance(output, list) and len(output) > 0:
            first_url = str(output[0])
        elif isinstance(output, dict) and "image" in output:
            first_url = str(output["image"])  # some models return dict
        else:
            first_url = str(output)

        return GenerateResponse(url=first_url)
    finally:
        try:
            shutil.rmtree(temp_dir)
        except Exception:
            pass 