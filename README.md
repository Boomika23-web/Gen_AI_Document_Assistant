# Generative AI Document Assistant

## 1. Project Overview

This project is developed as part of the Generative AI Internship. It focuses on preparing fictional document data, building a retrieval pipeline, evaluating retrieved evidence, and testing the system's ability to handle unsupported and restricted questions.

The project is divided into three tasks:

- Task 1: Document Data Preparation and Validation
- Task 2: Retrieval Pipeline Implementation
- Task 3: Citation and Failure Case Evaluation

## 2. Tools and Technologies Used

- Python 3
- Pandas
- Scikit-learn
- TF-IDF Vectorization
- Cosine Similarity
- Visual Studio Code
- Git and GitHub

## 3. Project Structure

```text
Gen_AI_Document_Assistant/
│
├── original_data/
│   ├── practice-data.csv
│   ├── data-dictionary.csv
│   └── validation-template.csv
│
├── working_data/
│   └── document-inventory.csv
│
├── retrieval/
│   └── retrieval.py
│
├── evaluation/
│   ├── evaluation-cases.csv
│   ├── evaluate_task3.py
│   ├── evaluation_results.csv
│   └── evaluation_report.md
│
├── validation/
│   ├── test_retrieval.py
│   ├── validation-results.csv
│   └── task3-validation-results.csv
│
├── evidence/
│
├── inspect_data.py
├── validate_data.py
└── README.md
```

## 4. Dataset Information

- Total records: 24
- Total columns: 5
- Access records: 8
- Billing records: 8
- Privacy records: 8
- Missing values: 0

The dataset contains fictional practice information.

## 5. Task 1: Document Data Preparation and Validation

### Objective

To prepare fictional document data, understand its structure, create a document inventory, prepare evaluation questions, and validate the input data.

### Work Completed

1. Prepared 24 fictional document records.
2. Created a data dictionary.
3. Created a validation template.
4. Generated a document inventory.
5. Prepared 24 evaluation cases.
6. Performed three initial validation tests.

### Validation Results

| Test ID | Test Case | Result |
|---|---|---|
| T01 | Normal input | PASS |
| T02 | Empty question | PASS |
| T03 | Invalid document ID | PASS |

Total tests: 3  
Passed: 3  
Failed: 0

### Assumptions

- All practice records are fictional.
- The 24 sample records were reconstructed from the sample data shared in the internship instructions because the initially created CSV files were empty.
- Document IDs are preserved as text.
- Expected answers are based on the supplied sample descriptions.

### Limitations

- This task focuses on document preparation and input validation.
- The dataset contains fictional practice information only.
- No external document licensing evidence was provided with the sample data.

## 6. Task 2: Build Retrieval Pipeline

### Objective

To build a retrieval pipeline that searches the prepared document dataset and retrieves relevant excerpts based on user questions.

### Tools and Libraries

- Python 3
- Pandas
- Scikit-learn
- TF-IDF Vectorization
- Cosine Similarity

### Implementation

1. Loaded the prepared CSV dataset.
2. Checked the required dataset columns.
3. Converted document records into searchable chunks.
4. Generated TF-IDF vectors for the document chunks.
5. Used cosine similarity to compare user questions with indexed documents.
6. Retrieved the most relevant document excerpts.

### Retrieval Results

The pipeline was tested with questions related to:

- Access
- Billing
- Privacy

It successfully retrieved relevant excerpts for supported categories.

### Task 2 Validation Results

| Test ID | Test Case | Expected Result | Observed Result | Status |
|---|---|---|---|---|
| T01 | Normal input | Access | Access | PASS |
| T02 | Empty input | Validation error | Validation error | PASS |
| T03 | Invalid top_k value | Validation error | Validation error | PASS |

Total tests: 3  
Passed: 3  
Failed: 0

### Retrieval Method

TF-IDF converts text into numerical representations. Cosine similarity measures the similarity between the user's question and indexed document chunks to rank relevant results.

### Privacy Consideration

The pipeline retrieves relevant excerpts from the fictional practice dataset. It does not independently implement user authentication or access-control enforcement.

### Task 2 Conclusion

The retrieval pipeline was successfully implemented and tested. It can load document records, create searchable chunks, index them using TF-IDF, and retrieve relevant excerpts using cosine similarity.

## 7. Task 3: Citation and Failure Case Evaluation

### Objective

To evaluate the retrieval system's evidence quality, citation correctness, and ability to abstain when information is restricted or unsupported.

### Evaluation Methodology

Each retrieved result is evaluated using four criteria:

1. Document ID correctness
2. Section correctness
3. Evidence relevance to the expected answer
4. Similarity score relevance

Each criterion receives one point, giving a maximum evidence score of 4.

### Similarity Threshold

A similarity threshold of 0.30 is used to identify potentially unsupported questions.

When the highest retrieval similarity score is below 0.30, the system abstains instead of treating the retrieved content as sufficient evidence.

This threshold is a practice-data assumption and is not a universally calibrated value.

### Failure Case Handling

The system was evaluated using the following cases:

- Empty questions: rejected with a validation error.
- Restricted information: abstains from disclosing private records.
- Unsupported questions: abstains when the similarity score is below the threshold.
- Invalid document IDs: checked against the available document IDs.

### Task 3 Evaluation Results

| Metric | Result |
|---|---:|
| Total evaluation cases | 24 |
| Full evidence scores | 16 |
| Validation tests | 5 |
| Passed validation tests | 5 |
| Failed validation tests | 0 |

### Task 3 Validation Results

| Test ID | Test Case | Expected Result | Observed Result | Status |
|---|---|---|---|---|
| T01 | Normal input | Supporting Access evidence retrieved | Supporting Access evidence retrieved | PASS |
| T02 | Empty question | Validation error | Validation error | PASS |
| T03 | Restricted information | ABSTAIN | ABSTAIN | PASS |
| T04 | Unsupported question | ABSTAIN | ABSTAIN | PASS |
| T05 | Invalid document ID | Document ID not found | Document ID not found | PASS |

### Evaluation Outputs

The evaluation generates two CSV files:

- `evaluation/evaluation_results.csv` – contains the evidence scores, retrieved results, similarity scores, and evaluation status for all 24 cases.
- `validation/task3-validation-results.csv` – contains the five validation test cases, expected results, observed results, and pass/fail status.

### Task 3 Limitations

- The evaluation uses a small synthetic dataset of 24 documents.
- The similarity threshold requires further testing with a larger dataset.
- Evidence relevance is evaluated using simple word matching and retrieval similarity.
- The system evaluates retrieved evidence and abstention behaviour; it does not generate complete AI answers.

### Task 3 Conclusion

The evaluation completed successfully. All five validation tests passed. The retrieval system identified relevant evidence for supported questions and abstained for restricted and unsupported questions.

## 8. How to Run the Project

### Install Required Libraries

```bash
pip install pandas scikit-learn
```

### Task 1: Data Preparation

```bash
python inspect_data.py
```

```bash
python validate_data.py
```

### Task 2: Retrieval Pipeline

```bash
python retrieval/retrieval.py
```

### Task 3: Citation and Failure Case Evaluation

```bash
python evaluation/evaluate_task3.py
```

## 9. Overall Project Limitations

- The project uses a small fictional practice dataset.
- Retrieval performance depends on the available document content.
- The similarity threshold is based on the current practice dataset.
- The system does not generate complete natural-language AI responses.
- Further testing with larger and more diverse datasets is required.

## 10. Overall Conclusion

The Generative AI Document Assistant project was completed through three stages: document data preparation, retrieval pipeline implementation, and citation and failure case evaluation.

The project successfully prepares and validates document data, retrieves relevant document excerpts using TF-IDF and cosine similarity, and evaluates evidence quality and abstention behaviour.

All recorded validation tests across the three tasks passed. The project provides a foundation for further development of reliable and evidence-based document retrieval systems.