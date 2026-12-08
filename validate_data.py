
import pandas as pd
import os

# Load the prepared dataset
data = pd.read_csv("original_data/practice-data.csv")

# Function to validate a document request
def check_document(document_id, question):

    if not question.strip():
        return "ERROR: Question is empty"

    if not document_id.strip():
        return "ERROR: Document ID is empty"

    if document_id not in data["document_id"].values:
        return "ERROR: Document ID not found"

    return "SUCCESS: Document found"


# Test 1: Normal input
test1 = check_document(
    "DOCUMENT-0002",
    "How can I review an invoice?"
)

# Test 2: Empty question
test2 = check_document(
    "DOCUMENT-0002",
    ""
)

# Test 3: Invalid document ID
test3 = check_document(
    "DOCUMENT-9999",
    "How do I reset access?"
)

# Store test results
results = [
    ["T01", "Normal input",
     "SUCCESS: Document found", test1],
    ["T02", "Empty question",
     "ERROR: Question is empty", test2],
    ["T03", "Invalid document ID",
     "ERROR: Document ID not found", test3]
]

validation = pd.DataFrame(
    results,
    columns=["test_id", "test_case", "expected", "observed"]
)

validation["pass_fail"] = (
    validation["expected"] == validation["observed"]
).map({True: "PASS", False: "FAIL"})

validation["evidence"] = "Recorded by validate_data.py"

# Save results
os.makedirs("validation", exist_ok=True)

validation.to_csv(
    "validation/validation-results.csv",
    index=False
)

print("\n========== VALIDATION RESULTS ==========\n")

for _, row in validation.iterrows():
    print(f"Test ID     : {row['test_id']}")
    print(f"Test Case   : {row['test_case']}")
    print(f"Expected    : {row['expected']}")
    print(f"Observed    : {row['observed']}")
    print(f"Result      : {row['pass_fail']}")
    print(f"Evidence    : {row['evidence']}")
    print("-" * 50)

print("\nAll validation results saved successfully!")
print("Total Tests :", len(validation))
print("Passed      :", (validation['pass_fail'] == 'PASS').sum())
print("Failed      :", (validation['pass_fail'] == 'FAIL').sum())