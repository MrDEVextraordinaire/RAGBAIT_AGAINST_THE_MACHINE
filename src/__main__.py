import fire
from src.indexer import build_index
from pathlib import Path


DEFAULT_MAX_CHUNK_SIZE = 2000
DEFAULT_K = 10

def check_query(query):
    query = query.strip()
    if not query:
        raise ValueError("Query can't be empty")
    return query

def check_positive_int(name, n):
    if isinstance(n, bool) or not isinstance(n, int) or n < 1:
        raise ValueError(f"{name} must be a positive int, got '{n}'")

def index(max_chunk_size=DEFAULT_MAX_CHUNK_SIZE):
    check_positive_int("max_chunk_size", max_chunk_size)

    if max_chunk_size > DEFAULT_MAX_CHUNK_SIZE:
        raise ValueError(
            f"max_chunk_size can't exceed {DEFAULT_MAX_CHUNK_SIZE} got {max_chunk_size}"
            )

    chunk_count = build_index(
        Path("data/raw"), Path("data/processed"), max_chunk_size=DEFAULT_MAX_CHUNK_SIZE)

    print(f"Ingestion complete! Indexed {chunk_count} chunks "
    "under data/processed/")


def search(query, k):
    query  = check_query(query)
    check_positive_int("query", k)
    print(f"search '{query}' with k={k}")


def search_dataset(dataset_path, k, save_directory):
    pass

def answer(query, k):
    pass

def answer_dataset(student_search_results_path, save_directory):
    pass

def evaluate(student_search_results_path, dataset_path):
    pass


COMMANDS = {
    "index": index,
    "search": search
}


if __name__ == "__main__":
    try:
        fire.Fire(COMMANDS)
    except ValueError as e:
        print(f"Error: {e}")
