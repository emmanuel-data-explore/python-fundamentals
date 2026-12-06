"""
Project 04 - AI-Powered Document Assistant (LLM APIs + RAG)
------------------------------------------------------------
Loads a local text file, finds the most relevant lines (simple RAG),
and answers your question using Gemini API (or Offline Demo Mode if no API key).

Optional AI setup:
  pip install google-genai
  set GEMINI_API_KEY=your_api_key_here

Run: python doc_assistant.py
"""

import os
from pathlib import Path

DOC_FILE = Path(__file__).parent / "sample_notes.txt"


def load_chunks(filepath):
    text = filepath.read_text(encoding="utf-8")
    return [line.strip() for line in text.splitlines() if line.strip()]


def retrieve_relevant_chunks(question, chunks, top_k=2):
    """Simple keyword-matching retriever (mini RAG)."""
    q_words = set(question.lower().split())
    scored = []
    for chunk in chunks:
        c_words = set(chunk.lower().split())
        score = len(q_words & c_words)
        scored.append((score, chunk))
    scored.sort(reverse=True, key=lambda x: x[0])
    return [chunk for score, chunk in scored[:top_k] if score > 0] or chunks[:top_k]


def ask_ai(question, context_chunks):
    context = "\n".join(context_chunks)
    api_key = os.getenv("GEMINI_API_KEY")

    if api_key:
        try:
            from google import genai
            client = genai.Client(api_key=api_key)
            prompt = (
                f"Answer the question using ONLY this context:\n{context}\n\n"
                f"Question: {question}"
            )
            response = client.models.generate_content(
                model="gemini-2.5-flash",
                contents=prompt,
            )
            return response.text
        except Exception as exc:
            return f"[API fallback] Could not call Gemini ({exc}).\nBest match:\n{context}"

    # Offline Demo Mode (works with zero setup!)
    return f"[Offline RAG Mode - set GEMINI_API_KEY for full AI]\nRelevant info found:\n{context}"


if __name__ == "__main__":
    chunks = load_chunks(DOC_FILE)
    print("Document loaded! Ask a question (or press Enter for demo).")
    user_q = input("Your question: ").strip() or "What is RAG?"
    matches = retrieve_relevant_chunks(user_q, chunks)
    print("\n--- Answer ---")
    print(ask_ai(user_q, matches))
