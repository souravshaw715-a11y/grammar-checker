"""
Grammar and Spell Checker using Gemma 3 (via Ollama)
Requirements:
  - Ollama installed and running locally
  - gemma3:4b (or larger) pulled
  - pip install ollama
Usage:
  python grammar_checker.py
"""

import ollama

MODEL = "gemma3:4b"  # Change to gemma3:12b or gemma3:27b if available

def correct_text(text):
    """
    Sends user text to Gemma 3 for grammar and spell correction.
    """
    prompt = (
        "You are a grammar and spelling correction assistant. "
        "Correct the following text for grammar, spelling, and punctuation errors. "
        "Do NOT change meaning or style. Output only the corrected version.\n\n"
        f"Text: {text}"
    )

    try:
        response = ollama.chat(
            model=MODEL,
            messages=[{"role": "user", "content": prompt}]
        )
    except Exception as e:
        print("⚠️ Error connecting to Ollama. Make sure it's running and model is pulled.")
        print("Details:", e)
        return None

    # Extract the text response
    corrected = response.get("message", {}).get("content", "")
    if not corrected:
        corrected = str(response)
    return corrected.strip()

def main():
    print("=== ✏️ Grammar & Spell Checker (Gemma 3) ===")
    print("Type or paste your text below. Type 'exit' to quit.\n")

    while True:
        user_input = input("Enter text: ").strip()
        if user_input.lower() in ("exit", "quit"):
            print("Goodbye!")
            break

        result = correct_text(user_input)
        if result:
            print("\n✅ Corrected Text:")
            print(result)
            print("-" * 50)
        else:
            print("❌ Failed to get a response from the model.\n")

if __name__ == "__main__":
    main()
