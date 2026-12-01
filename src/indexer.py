import json
from pathlib import Path
from src.chunking import list_corpus_files, read_text, chunk_fixed_size, chunk_file
from src.models import Chunk
from tqdm import tqdm

def build_index(corpus_path, processed_dir, max_chunk_size):

    chunks:list[Chunk] = []
    for path in tqdm(list_corpus_files(corpus_path)):
        text = read_text(path)
        if text is None:
            continue
        for start, end in chunk_file(path, text, max_chunk_size):
            chunks.append(
                Chunk(
                    file_path=str(path),
                    first_character_index=start,
                    last_character_index=end,
                    text=text[start:end],
                    lenn = len(text[start:end])
                    )
                    )

    for chunk in chunks[:3]:
        print(f"==>> chunks: {chunk}")
    processed_dir.mkdir(parents=True, exist_ok=True)
    with open(processed_dir / "chunks.json", "w", encoding="utf-8") as file:
        json.dump([chunk.model_dump() for chunk in chunks], file)
    return len(chunks)


# def split_markdown_sections(text):
