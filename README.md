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