import requests


def call_ollama(prompt: str, model: str = "mistral") -> str:
    response = requests.post(
        "http://localhost:11434/api/generate",
        json={
            "model": model,
            "prompt": prompt,
            "stream": False
        },
        timeout=120
    )

    response.raise_for_status()
    return response.json()["response"]


def build_prompt(question: str, context_chunks: list[str]) -> str:
    context = "\n\n".join(context_chunks)

    return f"""
You are DocIntel, a document intelligence assistant.

Answer the user's question using ONLY the provided context.
If the answer is not in the context, say: "I could not find this in the document."

Context:
{context}

Question:
{question}

Answer:
"""


def answer_question(question: str, search_results):
    docs = search_results["documents"][0]
    prompt = build_prompt(question, docs)
    answer = call_ollama(prompt)

    return {
        "answer": answer,
        "sources": docs
    }