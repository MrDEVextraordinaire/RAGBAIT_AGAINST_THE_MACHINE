from pathlib import Path
from src.chunking import list_corpus_files, read_text, fixed_chunker


files = list_corpus_files(Path("data/raw"))

total_chunks = 0


for path in files:
    text = read_text(path)
    if text is None:
        print(f"Error, skipped: {path}")
        continue
    for start, end in fixed_chunker(text, 2000):
        assert end - start <= 2000
        assert text[start:end] != ""
        total_chunks += 1

print(f"==>> total_chunk: {total_chunks}")

    # if path.suffix == ".py":
# and path.stat().st_size > 5000:
