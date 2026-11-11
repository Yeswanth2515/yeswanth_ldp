
from pathlib import Path
import nltk
from nltk.tokenize import sent_tokenize


nltk.download("punkt_tab")


file_path = Path("sample_document.txt")
text = file_path.read_text(encoding="utf-8")


sentences = sent_tokenize(text)

print("Number of sentences:", len(sentences))

for i, sentence in enumerate(sentences, start=1):
    print(f"\n--- Sentence {i} ---")
    print(sentence)
