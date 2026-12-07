
from ollama_config import client as ollama_client
import math

EMBEDDING_MODEL = "embeddinggemma"


def cosine_similarity(vector_a, vector_b):

    dot_product = sum(
        a * b for a, b in zip(vector_a, vector_b)
    )

    norm_a = math.sqrt(sum(a * a for a in vector_a))
    norm_b = math.sqrt(sum(b * b for b in vector_b))

    if norm_a == 0 or norm_b == 0:
        raise ValueError("Cannot compare zero-length vectors")

    return dot_product / (norm_a * norm_b)


def main():

    texts = [
        "How can I prevent division by zero errors?",

        "Check whether the denominator is zero before dividing.",

        "Use parameterized SQL queries to prevent SQL injection."
    ]

    print("Generating embeddings...\n")

    response = ollama_client.embed(
        model=EMBEDDING_MODEL,
        input=texts
    )

    embeddings = response["embeddings"]

    print("Number of embeddings:", len(embeddings))
    print("Vector dimensions:", len(embeddings[0]))

    similarity_1 = cosine_similarity(
        embeddings[0],
        embeddings[1]
    )

    similarity_2 = cosine_similarity(
        embeddings[0],
        embeddings[2]
    )

    print("\nSimilarity between related sentences:")
    print(round(similarity_1, 4))

    print("\nSimilarity between unrelated sentences:")
    print(round(similarity_2, 4))


if __name__ == "__main__":
    main()
