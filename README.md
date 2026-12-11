# Generative AI Document Assistant

## 1. Project Overview
This project is the first task of the Generative AI Internship. It focuses on preparing fictional document data, creating a document inventory, preparing evaluation questions and validating input data.

## 2. Tools Used
- Python 3
- Pandas
- Visual Studio Code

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
├── evaluation/
│   └── evaluation-cases.csv
│
├── validation/
│   └── validation-results.csv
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

## 5. Work Completed
1. Prepared 24 fictional document records.
2. Created a data dictionary.
3. Created a validation template.
4. Generated a document inventory.
5. Prepared 24 evaluation cases.
6. Performed three validation tests.

## 6. Validation Results

| Test ID | Test Case | Result |
|---|---|---|
| T01 | Normal input | PASS |
| T02 | Empty question | PASS |
| T03 | Invalid document ID | PASS |

Total tests: 3  
Passed: 3  
Failed: 0

## 7. Assumptions
- All practice records are fictional.
- The 24 sample records were reconstructed from the sample data shared in the internship instructions because the initially created CSV files were empty.
- Document IDs are preserved as text.
- Expected answers are taken from the supplied sample descriptions.

## 8. Limitations
- This task prepares document data and evaluation cases.
- A complete AI chatbot or retrieval system has not been implemented.
- The dataset contains fictional practice information only.
- No external document licensing evidence was provided with the sample data.

## 9. How to Run

Install Pandas:

```bash
pip install pandas
```

Run the data preparation program:

```bash
python inspect_data.py
```

Run the validation program:

```bash
python validate_data.py
```

## 10. Conclusion
The document preparation and initial validation activities have been completed. The project contains a document inventory, evaluation cases and validation results for the fictional practice dataset.


## 11. Task 2: Build Retrieval Pipeline

### Objective
To build a retrieval pipeline that searches the prepared document dataset and retrieves relevant excerpts based on user questions.

### Tools and Libraries
- Python 3
- Pandas
- Scikit-learn
- TF-IDF Vectorization
- Cosine Similarity
- VS Code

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

It successfully retrieved relevant excerpts for these categories.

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
The retrieval pipeline was successfully implemented and tested. It can load document records, create searchable chunks, index them using TF-IDF and retrieve relevant excerpts using cosine similarity. All three validation tests passed.