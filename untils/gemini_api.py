import base64
from google import genai
from common.app_settings import settings
from typing import Annotated, Optional
from fastapi import Depends
from tenacity import (
    retry,
    stop_after_attempt,
    wait_exponential,
    retry_if_exception_type,
)
from google.api_core.exceptions import (
    ServiceUnavailable,
    InternalServerError,
    Aborted,
    ResourceExhausted,
    DeadlineExceeded,
)
import re


class GeminiApi:
    def __init__(self):
        self.client = genai.Client(api_key=settings.GEMINI_API_KEY)
        self.model = settings.GEMINI_API_MODEL

    @retry(
        stop=stop_after_attempt(5),
        wait=wait_exponential(multiplier=1, min=4, max=20),
        retry=retry_if_exception_type(
            (
                ServiceUnavailable,
                InternalServerError,
                Aborted,
                ResourceExhausted,
                DeadlineExceeded,
            )
        ),
    )
    async def generate_response(self, prompt: str) -> Optional[str]:
        try:
            print("Attempting to generate text-only response...")
            response = await self.client.aio.models.generate_content(
                model=self.model, contents=prompt
            )
            print("Response generated successfully.")
            return response.text
        except Exception as e:
            print(f"FATAL: Could not get response from Gemini: {e}")
            return None

    @retry(
        stop=stop_after_attempt(5),
        wait=wait_exponential(multiplier=1, min=4, max=20),
        retry=retry_if_exception_type(
            (
                ServiceUnavailable,
                InternalServerError,
                Aborted,
                ResourceExhausted,
                DeadlineExceeded,
            )
        ),
    )
    async def generate_content_with_image(
        self, image_file, mime_type: str, prompt: str
    ) -> Optional[str]:
        try:
            print(f"Uploading file with MIME type: {mime_type}...")

            uploaded_file = self.client.files.upload(
                file=image_file,
                config={"mime_type": mime_type},
            )

            contents = [prompt, uploaded_file]

            print("Attempting to generate response with image and text...")
            response = await self.client.aio.models.generate_content(
                model=self.model, contents=contents
            )
            print("Response with image generated successfully.")
            
            self.client.files.delete(name=uploaded_file.name)
            print(f"Deleted uploaded file: {uploaded_file.name}")

            return response.text
        except Exception as e:
            print(f"FATAL: Could not get response from Gemini with image: {e}")
            return None

    def clean_json_markdown(self, text: str) -> str:
        """Очищує JSON від Markdown-обгортки."""
        pattern = r"```(?:json)?(.*?)```"
        match = re.search(pattern, text, re.DOTALL)
        if match:
            return match.group(1).strip()
        return text.strip()


GeminiApiDependency = Annotated[GeminiApi, Depends(GeminiApi)]