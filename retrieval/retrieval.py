import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from pathlib import Path


# Locate project directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Dataset path
DATA_PATH = BASE_DIR / "original_data" / "practice-data.csv"


def load_documents():
    """Load and validate the document dataset."""

    if not DATA_PATH.exists():
        raise FileNotFoundError("Practice dataset not found.")

    df = pd.read_csv(DATA_PATH)

    required_columns = [
        "document_id",
        "section",
        "text",
        "question",
        "expected_answer"
    ]

    if not all(column in df.columns for column in required_columns):
        raise ValueError("Dataset is missing required columns.")

    df = df.dropna(subset=["document_id", "section", "text"])

    return df


def create_chunks(df):
    """Convert document records into searchable chunks."""

    chunks = []

    for _, row in df.iterrows():

        chunk = {
            "document_id": str(row["document_id"]),
            "section": str(row["section"]),
            "text": str(row["text"]),
            "search_text": (
                str(row["section"]) + " " +
                str(row["text"]) + " " +
                str(row["question"])
            )
        }

        chunks.append(chunk)

    return chunks


class RetrievalPipeline:

    def __init__(self, chunks):

        if not chunks:
            raise ValueError("Cannot create an index from empty documents.")

        self.chunks = chunks

        self.vectorizer = TfidfVectorizer(
            stop_words=None,
            ngram_range=(1, 2),
            sublinear_tf=True
        )

        self.document_vectors = self.vectorizer.fit_transform(
            [chunk["search_text"] for chunk in chunks]
        )

    def retrieve(self, question, top_k=3):

        if not isinstance(question, str) or not question.strip():
            raise ValueError("Please enter a valid question.")

        if not isinstance(top_k, int) or top_k < 1:
            raise ValueError("top_k must be a positive integer.")

        query_vector = self.vectorizer.transform([question])

        scores = cosine_similarity(
            query_vector,
            self.document_vectors
        ).flatten()

        ranked_indices = scores.argsort()[::-1]

        results = []

        for index in ranked_indices:

            if scores[index] <= 0:
                continue

            chunk = self.chunks[index]

            results.append({
                "document_id": chunk["document_id"],
                "section": chunk["section"],
                "text": chunk["text"],
                "similarity_score": round(float(scores[index]), 4)
            })

            if len(results) >= top_k:
                break

        return results


if __name__ == "__main__":

    try:

        documents = load_documents()

        chunks = create_chunks(documents)

        retriever = RetrievalPipeline(chunks)

        print(f"Documents loaded: {len(documents)}")
        print(f"Chunks indexed: {len(chunks)}")

        question = input("\nEnter your question: ")

        results = retriever.retrieve(question)

        print("\nRetrieved Results:")

        if not results:
            print("No relevant documents found.")

        for result in results:

            print("\nDocument ID:", result["document_id"])
            print("Section:", result["section"])
            print("Text:", result["text"])
            print("Similarity:", result["similarity_score"])

    except (FileNotFoundError, ValueError) as error:

        print("\nError:", error)
        