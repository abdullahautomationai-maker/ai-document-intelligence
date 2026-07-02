import ollama
import json
import os

OLLAMA_HOST = os.getenv("OLLAMA_HOST", "http://localhost:11434")
client = ollama.Client(host=OLLAMA_HOST)

MODEL_NAME = "qwen2.5:3b"


def generate_summary(text: str) -> str:
    prompt = f"Summarize the following document in 3-5 concise sentences:\n\n{text[:4000]}"
    response = client.generate(model=MODEL_NAME, prompt=prompt)
    return response["response"].strip()


def generate_all_metadata(text: str) -> dict:
    prompt = f"""Analyze this document and respond with ONLY a valid JSON object (no extra text, no markdown) in this exact format:

{{
  "key_points": ["point 1", "point 2", "point 3"],
  "keywords": ["keyword1", "keyword2", "keyword3"],
  "important_dates": ["date1", "date2"],
  "people_mentioned": ["name1", "name2"]
}}

If a category has nothing relevant, use an empty array [].

Document:
{text[:4000]}"""

    response = client.generate(model=MODEL_NAME, prompt=prompt)
    return _safe_parse_json_object(response["response"])


def answer_question(text: str, question: str) -> str:
    prompt = f"""Based on the following document, answer the question concisely.

Document:
{text[:4000]}

Question: {question}
Answer:"""
    response = client.generate(model=MODEL_NAME, prompt=prompt)
    return response["response"].strip()


def _safe_parse_json_object(raw_text: str) -> dict:
    try:
        start = raw_text.find("{")
        end = raw_text.rfind("}") + 1
        json_str = raw_text[start:end]
        return json.loads(json_str)
    except Exception:
        return {
            "key_points": [],
            "keywords": [],
            "important_dates": [],
            "people_mentioned": []
        }