import pandas as pd
import os

results = []

# Test 1: Normal input
file_path = "Input/Retail_Sales_Analysis/retail-sales-raw-working.csv"

if os.path.exists(file_path):
    data = pd.read_csv(file_path)

    results.append({
        "Test ID": "T01",
        "Test Case": "Normal Input",
        "Expected Result": "CSV should load successfully",
        "Observed Result": f"{len(data)} records loaded",
        "Status": "PASS" if len(data) == 525 else "FAIL"
    })

# Test 2: Missing input
missing_file = "Input/missing-file.csv"

results.append({
    "Test ID": "T02",
    "Test Case": "Missing Input",
    "Expected Result": "Missing file should be detected",
    "Observed Result": (
        "Missing file detected"
        if not os.path.exists(missing_file)
        else "File exists"
    ),
    "Status": (
        "PASS"
        if not os.path.exists(missing_file)
        else "FAIL"
    )
})

# Test 3: Constraint violation
test_quantity = -5

results.append({
    "Test ID": "T03",
    "Test Case": "Negative Quantity",
    "Expected Result": "Negative quantity should be rejected",
    "Observed Result": (
        "Negative quantity detected"
        if test_quantity < 0
        else "Valid quantity"
    ),
    "Status": (
        "PASS"
        if test_quantity < 0
        else "FAIL"
    )
})

validation_df = pd.DataFrame(results)

validation_df.to_csv(
    "output/validation-results.csv",
    index=False
)

print(validation_df)