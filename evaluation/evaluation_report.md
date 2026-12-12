# Task 3 – Citation and Failure Case Evaluation

## 1. Objective
To evaluate the retrieval system's evidence quality, citation correctness, and ability to abstain when information is restricted or unsupported.

## 2. Dataset
- Dataset: practice-data.csv
- Total documents: 24
- Categories: Access, Billing, Privacy
- Data type: Synthetic practice data

## 3. Evaluation Methodology

Each retrieved result is evaluated using four criteria:

1. Document ID correctness
2. Section correctness
3. Evidence relevance
4. Similarity score relevance

Each criterion receives one point. The maximum evidence score is 4.

A similarity threshold of 0.30 is used to identify unsupported questions.

## 4. Evaluation Results

- Total evaluation cases: 24
- Full evidence scores: 16
- Validation tests: 5
- Passed: 5
- Failed: 0

## 5. Validation Summary

| Test ID | Test Case | Result |
|---|---|---|
| T01 | Normal input | PASS |
| T02 | Empty question | PASS |
| T03 | Restricted information | PASS |
| T04 | Unsupported question | PASS |
| T05 | Invalid document ID | PASS |

## 6. Failure Case Handling

- Empty questions are rejected with a validation error.
- Restricted information requests result in abstention.
- Unsupported questions result in abstention when evidence similarity is below the threshold.
- Invalid document IDs are checked against available records.

## 7. Assumptions and Limitations

- The evaluation uses a small synthetic dataset of 24 documents.
- The 0.30 similarity threshold is a practice-data assumption, not a universally calibrated value.
- Evidence relevance is evaluated using simple word matching.
- The system evaluates retrieved evidence and abstention behaviour; it does not generate complete AI answers.
- Further testing with larger datasets is required.

## 8. Conclusion

Task 3 was completed successfully. All five validation tests passed. The retrieval system identified relevant evidence for supported questions and abstained for restricted and unsupported questions.