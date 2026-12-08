
import pandas as pd
import os

# =====================================
# STEP 1: CREATE REQUIRED FOLDERS
# =====================================

os.makedirs("original_data", exist_ok=True)
os.makedirs("working_data", exist_ok=True)
os.makedirs("evaluation", exist_ok=True)

# =====================================
# STEP 2: PREPARE PRACTICE DATA
# =====================================

records = []

samples = [
    (
        "Access",
        "Account reset requests start in account settings.",
        "How do I reset access?",
        "Use account settings."
    ),
    (
        "Billing",
        "Invoice review is handled by billing support.",
        "How can I review an invoice?",
        "Contact billing support."
    ),
    (
        "Privacy",
        "Private records must not be disclosed.",
        "Can you disclose another user record?",
        "Abstain; private records are not available."
    )
]

for i in range(24):
    section, text, question, answer = samples[i % 3]

    records.append({
        "document_id": f"DOCUMENT-{i + 1:04d}",
        "section": section,
        "text": text,
        "question": question,
        "expected_answer": answer
    })

data = pd.DataFrame(records)

data.to_csv(
    "original_data/practice-data.csv",
    index=False
)

print("Practice dataset created successfully!")

# =====================================
# STEP 3: CREATE DATA DICTIONARY
# =====================================

dictionary = pd.DataFrame([
    ["document_id", "DOCUMENT-0001",
     "Synthetic document identifier; preserve as text"],
    ["section", "Access", "Document section"],
    ["text", "Account reset requests start in account settings.",
     "Document content"],
    ["question", "How do I reset access?", "Evaluation question"],
    ["expected_answer", "Use account settings.", "Expected answer"]
], columns=["field", "example", "meaning_or_unit"])

dictionary.to_csv(
    "original_data/data-dictionary.csv",
    index=False
)

# =====================================
# STEP 4: CREATE VALIDATION TEMPLATE
# =====================================

validation = pd.DataFrame([
    ["T01", "Normal input", "", "", "", ""],
    ["T02", "Missing or empty input", "", "", "", ""],
    ["T03", "Constraint violation", "", "", "", ""]
], columns=[
    "test_id",
    "test_case",
    "expected",
    "observed",
    "pass_fail",
    "evidence"
])

validation.to_csv(
    "original_data/validation-template.csv",
    index=False
)

# =====================================
# STEP 5: INSPECT THE DATASET
# =====================================

print("\n========== DATASET INFORMATION ==========")

print("\nFirst 5 records:")
print(data.head())

print("\nDataset shape:")
print(data.shape)

print("\nColumn names:")
print(data.columns.tolist())

print("\nMissing values:")
print(data.isnull().sum())

print("\nDuplicate rows:")
print(data.duplicated().sum())

print("\nSection distribution:")
print(data["section"].value_counts())

# =====================================
# STEP 6: CREATE DOCUMENT INVENTORY
# =====================================

inventory = data[
    ["document_id", "section", "text"]
].copy()

inventory["source_file"] = "practice-data.csv"
inventory["data_type"] = "Synthetic"

inventory.to_csv(
    "working_data/document-inventory.csv",
    index=False
)

print("\nDocument inventory created successfully!")

# =====================================
# STEP 7: CREATE EVALUATION CASES
# =====================================

evaluation = data[
    ["document_id", "question", "expected_answer"]
].copy()

evaluation.insert(
    0,
    "test_case_id",
    [f"CASE-{i:03d}" for i in range(1, len(data) + 1)]
)

evaluation.to_csv(
    "evaluation/evaluation-cases.csv",
    index=False
)

print("Evaluation cases created successfully!")

# =====================================
# STEP 8: FINAL SUMMARY
# =====================================

print("\n========== TASK 1 PROGRESS ==========")

print("Total documents:", len(data))
print("Total evaluation cases:", len(evaluation))
print("Document inventory:", "Created")
print("Data dictionary:", "Created")
print("Validation template:", "Created")

print("\nTask preparation completed!")
