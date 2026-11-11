
from pathlib import Path


file_path = Path("sample_document.txt")


text = file_path.read_text(encoding="utf-8")


print("Document content:")
print(text)


print("\nDocument information:")
print("Filename:", file_path.name)
print("Characters:", len(text))
