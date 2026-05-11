from time import sleep
from pypdf import PdfReader
import time
from dotenv import load_dotenv
from psycopg import save_embedding, search_similar
import re
import os

load_dotenv()

from gemini import generate_answer
from embedding import getEmbedding


def clean_text(text):
    text = re.sub(r"\s+", " ", text)

    lines = text.split(".")

    cleaned = []

    for line in lines:
        line = line.strip()

        if len(line) < 30:
            continue

        if re.search(r"\.{5,}", line):
            continue

        if re.search(r"[`]{2,}|[,]{2,}|[-]{2,}", line):
            continue

        cleaned.append(line)

    return " ".join(cleaned)


def chunk_text(text, size=500):
    for i in range(0, len(text), size):
        yield text[i : i + size]


def doc_ingestion(pdffile):
    reader = PdfReader(pdffile)
    for i, page in enumerate(reader.pages):
        print(i + 1, "page embedded")
        text = clean_text(page.extract_text())
        chunks = chunk_text(text)
        for chunk in chunks:
            print(chunk, "chuk")
            resp = getEmbedding(chunk)
            embeddings = resp.embeddings[0].values
            save_embedding(chunk, embeddings)


# doc_ingestion("iso27001.pdf")


def ConvertQuestionEmbedding(qes):
    ques = getEmbedding(qes)
    embeddings = ques.embeddings[0].values
    hi = search_similar(embeddings)
    return hi


while True:
    question = input("Type your question here : ")

    if question == "exit":
        break

    result = ConvertQuestionEmbedding(question)
    result2 = generate_answer(question, result)
    print(result2)
