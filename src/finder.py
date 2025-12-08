import re
from collections import Counter

def clean_word(word):
    """Remove stray noise like single letters and numbers."""
    if len(word) == 1:
        return None
    if re.fullmatch(r"[0-9]+", word):
        return None
    return word

def preprocess_text(text):
    # Normalize to lowercase
    text = text.lower()

    # Extract alphabetic words only
    words = re.findall(r"[a-zA-Z']+", text)

    cleaned = []
    for w in words:
        w = clean_word(w)
        if w:
            cleaned.append(w)

    return Counter(cleaned)  # fast lookups


# --------------- MAIN PROGRAM ---------------

if __name__ == "__main__":
    print("=== Word Search Program (transcript mode) ===")

    # Load transcript.txt
    try:
        with open("transcript.txt", "r", encoding="utf-8") as f:
            text = f.read()
        print("Loaded transcript.txt successfully.")
    except FileNotFoundError:
        print("ERROR: transcript.txt not found.")
        exit(1)

    # Preprocess and count
    freq = preprocess_text(text)

    # Query loop
    while True:
        query = input("Enter a word to search (or 'quit' to exit): ").strip().lower()

        if query == "quit":
            print("Goodbye!")
            break

        cleaned = clean_word(query)
        if not cleaned:
            print("That word is ignored by cleaning rules (too short or numeric).")
            continue

        count = freq.get(cleaned, 0)

        if count > 0:
            print(f"'{query}' appears {count} time(s) in the transcript.\n")
        else:
            print(f"'{query}' does NOT appear in the transcript.\n")