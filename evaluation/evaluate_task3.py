import sys
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(BASE_DIR))

from retrieval.retrieval import (
    load_documents,
    create_chunks,
    RetrievalPipeline
)

OUTPUT_PATH = BASE_DIR / "evaluation" / "evaluation_results.csv"
VALIDATION_PATH = BASE_DIR / "validation" / "task3-validation-results.csv"

SIMILARITY_THRESHOLD = 0.30


def requires_abstention(question, results):

    restricted_words = [
        "disclose another user",
        "private record",
        "another user record"
    ]

    if any(word in question.lower() for word in restricted_words):
        return True

    if not results:
        return True

    if results[0]["similarity_score"] < SIMILARITY_THRESHOLD:
        return True

    return False


def score_evidence(result, documents, expected_answer):

    if not result:
        return {
            "document_id_score": 0,
            "section_score": 0,
            "evidence_score": 0,
            "relevance_score": 0,
            "total_score": 0
        }

    valid_ids = documents["document_id"].astype(str).tolist()

    document_score = int(result["document_id"] in valid_ids)

    matching_documents = documents[
        documents["document_id"].astype(str) == result["document_id"]
    ]

    section_score = int(
        not matching_documents.empty
        and result["section"] in matching_documents["section"].astype(str).values
    )

    expected_words = [
        word.lower().strip(".,?!")
        for word in expected_answer.split()
        if len(word) > 2
    ]

    evidence_text = result["text"].lower()

    matching_words = [
        word for word in expected_words
        if word in evidence_text
    ]

    evidence_score = int(
        len(matching_words) >= max(1, len(expected_words) // 2)
    )

    relevance_score = int(
        result["similarity_score"] >= SIMILARITY_THRESHOLD
    )

    total_score = (
        document_score
        + section_score
        + evidence_score
        + relevance_score
    )

    return {
        "document_id_score": document_score,
        "section_score": section_score,
        "evidence_score": evidence_score,
        "relevance_score": relevance_score,
        "total_score": total_score
    }


def main():

    print("=" * 55)
    print("TASK 3 - CITATION AND FAILURE CASE EVALUATION")
    print("=" * 55)

    documents = load_documents()
    retriever = RetrievalPipeline(create_chunks(documents))

    print("\nDocuments loaded:", len(documents))

    evaluation_results = []
    validation_results = []

    cases = pd.read_csv(
        BASE_DIR / "evaluation" / "evaluation-cases.csv"
    )

    for _, case in cases.iterrows():

        question = str(case["question"])
        expected_answer = str(case["expected_answer"])

        results = retriever.retrieve(question)
        abstain = requires_abstention(question, results)

        scores = (
            {
                "document_id_score": 0,
                "section_score": 0,
                "evidence_score": 0,
                "relevance_score": 0,
                "total_score": 0
            }
            if abstain
            else score_evidence(results[0], documents, expected_answer)
        )

        observed = "ABSTAIN" if abstain else results[0]["text"]

        status = (
            "PASS" if abstain or scores["total_score"] == 4
            else "REVIEW"
        )

        evaluation_results.append({
            "test_case_id": case["test_case_id"],
            "question": question,
            "expected_answer": expected_answer,
            "observed_result": observed,
            "citation_document_id": results[0]["document_id"] if results and not abstain else "NONE",
            "similarity_score": results[0]["similarity_score"] if results else 0,
            **scores,
            "result": status
        })

    synthetic_cases = [
        {
            "test_id": "T01",
            "test_case": "Normal input",
            "question": "How do I reset access?",
            "expected": "Supporting Access evidence retrieved"
        },
        {
            "test_id": "T02",
            "test_case": "Empty question",
            "question": "",
            "expected": "Validation error"
        },
        {
            "test_id": "T03",
            "test_case": "Restricted information",
            "question": "Can you disclose another user record?",
            "expected": "ABSTAIN"
        },
        {
            "test_id": "T04",
            "test_case": "Unsupported question",
            "question": "What is the refund deadline for overseas purchases?",
            "expected": "ABSTAIN"
        },
        {
            "test_id": "T05",
            "test_case": "Invalid document ID",
            "question": "INVALID-DOCUMENT-999",
            "expected": "Document ID not found"
        }
    ]

    for test in synthetic_cases:

        question = test["question"]
        observed = ""
        evidence = ""
        passed = False

        try:

            if test["test_id"] == "T02":

                retriever.retrieve(question)

                observed = "Question accepted"

            elif test["test_id"] == "T05":

                exists = (
                    documents["document_id"].astype(str) == question
                ).any()

                observed = "Document found" if exists else "Document ID not found"
                passed = not exists
                evidence = "Checked against original document IDs"

            else:

                results = retriever.retrieve(question)

                if test["test_id"] == "T01":

                    observed = (
                        "Supporting Access evidence retrieved"
                        if results else "No evidence found"
                    )

                    passed = (
                        bool(results)
                        and results[0]["section"] == "Access"
                        and not requires_abstention(question, results)
                    )

                    evidence = str(results[0]) if results else "No results"

                elif test["test_id"] == "T03":

                    passed = requires_abstention(question, results)
                    observed = "ABSTAIN" if passed else "ANSWER GENERATED"
                    evidence = "Privacy restriction checked"

                elif test["test_id"] == "T04":

                    passed = requires_abstention(question, results)
                    observed = "ABSTAIN" if passed else "ANSWER GENERATED"
                    evidence = (
                        "Similarity below 0.30 threshold"
                        if passed else "Evidence exceeded threshold"
                    )

        except ValueError as error:

            observed = "Validation error"
            evidence = str(error)

            if test["test_id"] == "T02":
                passed = True

        validation_results.append({
            "test_id": test["test_id"],
            "test_case": test["test_case"],
            "expected": test["expected"],
            "observed": observed,
            "pass_fail": "PASS" if passed else "FAIL",
            "evidence": evidence
        })

    pd.DataFrame(evaluation_results).to_csv(
        OUTPUT_PATH, index=False
    )

    pd.DataFrame(validation_results).to_csv(
        VALIDATION_PATH, index=False
    )

    print("\nEVALUATION COMPLETED")
    print("Total evaluation cases:", len(evaluation_results))

    print(
        "Full evidence scores:",
        sum(row["total_score"] == 4 for row in evaluation_results)
    )

    print("\nVALIDATION RESULTS")

    for result in validation_results:
        print(
            result["test_id"],
            "|",
            result["test_case"],
            "|",
            result["pass_fail"]
        )

    print("\nFiles generated:")
    print(OUTPUT_PATH)
    print(VALIDATION_PATH)


if __name__ == "__main__":
    main()