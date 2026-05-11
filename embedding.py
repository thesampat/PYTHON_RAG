from google import genai
from google.genai.types import EmbedContentConfig
import os

client = genai.Client(api_key=os.getenv("GENAIAPI"))


def getEmbedding(content):
    response = client.models.embed_content(
        model="gemini-embedding-001",
        contents=[content],
        config=EmbedContentConfig(
            task_type="RETRIEVAL_DOCUMENT",  # Optional
            output_dimensionality=3072,  # Optional
            title="Driver's License",  # Optional
        ),
    )
    return response
