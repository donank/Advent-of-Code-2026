from collections import Counter
import math
from pathlib import Path


def product_of_top_ids(id_counts: Counter) -> tuple[int, list[tuple[int, int]]]:
    
    # Get the three most common IDs and their counts
    top_ids = id_counts.most_common(3)
    # Calculate the product of the top three IDs
    product = math.prod(id for id, id_freq in top_ids)
    return product, top_ids

def product_of_bottom_ids(id_counts: Counter) -> tuple[int, list[tuple[int, int]]]:
    # Get the three least common IDs and their counts
    bottom_ids = id_counts.most_common()[:-4:-1]
    # Calculate the product of the bottom three IDs
    product = math.prod(id for id, id_freq in bottom_ids)
    return product, bottom_ids


def load_ids(file_path: Path) -> list[int]:
    # Read the file and convert each line to an integer, ignoring empty lines
    lines = file_path.read_text(encoding="utf-8").splitlines()
    return [int(line.strip()) for line in lines if line.strip()]


if __name__ == "__main__":
    # Load the dataset and compute the product of the top three IDs
    dataset_path = Path("Day 1/dataset.txt")
    ids = load_ids(dataset_path)
    # Count the frequency of each ID
    id_counts = Counter(ids)
    # Get the three most common IDs and their counts
    result_top, top_three = product_of_top_ids(id_counts)
    # Get the three least common IDs and their counts
    result_bottom, bottom_three = product_of_bottom_ids(id_counts)

    print("Top 3 IDs (id, count):", top_three)
    print("Product of 3 most common IDs:", result_top)
    print("Bottom 3 IDs (id, count):", bottom_three)
    print("Product of 3 least common IDs:", result_bottom)