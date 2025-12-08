from collections import Counter
import re

# --- Load transcript ---
with open("C:/Users/ansle/Downloads/EE1301/EE1301_Final_Project/transcript.txt", "r", encoding="utf-8") as f:
    text = f.read()

# --- User Inputs ---
try:
    top_n = int(input("How many top words do you want? "))
except:
    print("Invalid number, defaulting to 10.")
    top_n = 10

remove_stopwords = input("Remove stopwords? (y/n): ").strip().lower() == "y"

# --- Stopword List (customizable) ---
stopwords = {
    "the", "and", "a", "an", "to", "in", "on", "for", "of",
    "it", "is", "that", "this", "with", "as", "at", "be", "if",
    "you", "i", "me", "we", "they", "he", "she", "them",
    "but", "or", "not", "so", "just", "yeah", "um", "uh"
}

# --- Clean and Normalize Text ---
# 1. Lowercase everything
text = text.lower()

# 2. Extract only words (letters only)
words = re.findall(r"[a-zA-Z]+", text)

# 3. Remove single-letter noise (except "a", "i" which we already stopword)
words = [w for w in words if len(w) > 1]

# 4. Remove stopwords if user chose to
if remove_stopwords:
    words = [w for w in words if w not in stopwords]

# --- Count frequencies ---
counter = Counter(words)

# --- Select top N ---
top_words = counter.most_common(top_n)

# --- Output ---
print("\nTop", top_n, "most frequent words:\n")
for word, count in top_words:
    print(f"{word}: {count}")