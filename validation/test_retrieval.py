from retrieval.retrieval import load_documents, create_chunks, RetrievalPipeline


def run_tests():

    documents = load_documents()
    chunks = create_chunks(documents)
    retriever = RetrievalPipeline(chunks)

    tests = [
        {
            "test_id": "T01",
            "name": "Normal input",
            "question": "How do I reset access?",
            "expected": "Access"
        },
        {
            "test_id": "T02",
            "name": "Empty input",
            "question": "",
            "expected": "Validation error"
        },
        {
            "test_id": "T03",
            "name": "Constraint violation",
            "question": "How do I reset access?",
            "top_k": 0,
            "expected": "Validation error"
        }
    ]

    for test in tests:

        print("\n-----------------------------")
        print(test["test_id"], "-", test["name"])

        try:

            results = retriever.retrieve(
                test["question"],
                test.get("top_k", 3)
            )

            observed = results[0]["section"] if results else "No results"

        except ValueError:
            observed = "Validation error"

        status = "PASS" if observed == test["expected"] else "FAIL"

        print("Expected:", test["expected"])
        print("Observed:", observed)
        print("Status:", status)


if __name__ == "__main__":
    run_tests()