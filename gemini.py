from google import genai
import os

client = genai.Client(api_key=os.getenv("GENAIAPI"))


def generate_answer(question, results):
    context = "\n".join([row[0] for row in results])

    prompt = f"""
    Answer the question using the context below.

    Context:
    {context}

    Question:
    {question}
    """

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt,
        config={
            "temperature": 0,
            "top_p": 0.95,
            "top_k": 20,
        },
    )

    return response.text
