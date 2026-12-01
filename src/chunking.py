from pathlib import Path


def list_corpus_files(root: Path):
    all_files = root.rglob('*')
    return sorted(
        f for f in all_files if f.is_file()
            and f.suffix in {".py", ".md"})


def read_text(path):
    try:
        with open(path, "r", encoding="utf-8", newline="") as f:
            return f.read()
    except (OSError, UnicodeDecodeError):
        return None


def chunk_fixed_size(text, max_chunk_size):
    chunks = []
    start = 0
    while start < len(text):
        end = min(start + max_chunk_size, len(text))
        chunks.append((start, end))
        start = end
    return chunks

def split_markdown(text):
    cut_points = [0]
    position = 0
    for line in text.splitlines(keepends=True):
        if line.startswith("#") and position != 0:
            cut_points.append(position)
            # print(f"==>> cut_points: {cut_points}")
            # print(f"==>> cut_points[1]: {cut_points[1:]}")

            # print(f"==>> line: {line}")
        position += len(line)

        # if 23 < position < 684:
            # print(f"[{line.strip()}]")
        # print(f"==>> position: {position}")
    cut_points.append(len(text))

    return [(end, start) for end, start in zip(cut_points ,cut_points[1:])]


def chunk_file(path, text, max_chunk_size):
    if not text:
        return []
    if path.suffix == ".md":
        sections = split_markdown(text)
        chunked = []
        for start, end in sections:
            if end - start <= max_chunk_size:
                chunked.append((start, end))
                continue
            for big_s, big_e in chunk_fixed_size(text[start:end], max_chunk_size):
                chunked.append((start + big_s, start + big_e))
        return chunked
    return chunk_fixed_size(text, max_chunk_size)
