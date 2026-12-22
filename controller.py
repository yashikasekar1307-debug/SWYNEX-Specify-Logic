# SWYNEX - Digital Controller Simulation

def digital_controller(reset, enable, input_a, input_b):

    inputs = [reset, enable, input_a, input_b]

    if any(x is None for x in inputs):
        return "Missing input"

    if any(x not in (0, 1) for x in inputs):
        return "Invalid input"

    if reset == 1:
        return 0

    return enable & input_a & input_b


# Normal test case
result = digital_controller(0, 1, 1, 1)

print("Digital Controller Output:", result)
# Validation Test 1: Normal input
print("Test 1:", digital_controller(0, 1, 1, 1))

# Validation Test 2: Reset active
print("Test 2:", digital_controller(1, 1, 1, 1))

# Validation Test 3: Enable disabled
print("Test 3:", digital_controller(0, 0, 1, 1))
# Test 4: Missing input
print("Test 4:", digital_controller(0, 1, None, 1))

# Test 5: Invalid input
print("Test 5:", digital_controller(0, 1, 2, 1))
import csv

print("\n--- Dataset Validation ---")

passed = 0
failed = 0

with open("input/practice-data.csv", newline="") as file:
    reader = csv.DictReader(file)

    for row in reader:
        result = digital_controller(
            int(row["reset"]),
            int(row["enable"]),
            int(row["input_a"]),
            int(row["input_b"])
        )

        expected = int(row["expected_output"])

        if result == expected:
            status = "PASS"
            passed += 1
        else:
            status = "FAIL"
            failed += 1

        print(row["case_id"], ":", status)

print("\nTotal Passed:", passed)
print("Total Failed:", failed)