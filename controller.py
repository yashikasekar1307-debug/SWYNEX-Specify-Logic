# SWYNEX - Digital Controller Simulation

import csv

def digital_controller(reset, enable, input_a, input_b):
    inputs = [reset, enable, input_a, input_b]

    if any(x is None for x in inputs):
        return "Missing input"

    if any(x not in (0, 1) for x in inputs):
        return "Invalid input"

    if reset == 1:
        return 0

    return enable & input_a & input_b


print("=" * 70)
print("       DIGITAL CONTROLLER - SPECIFY LOGIC")
print("=" * 70)

print("Logic: Output = (NOT reset) AND enable AND A AND B")

print("\nPART 1: TRUTH TABLE")
print("-" * 70)

print("Case | Reset | Enable | A | B | Expected | Observed | Result")
print("-" * 70)

passed = 0
failed = 0

with open("input/practice-data.csv", newline="") as file:
    reader = csv.DictReader(file)

    for row in reader:
        reset = int(row["reset"])
        enable = int(row["enable"])
        a = int(row["input_a"])
        b = int(row["input_b"])

        expected = int(row["expected_output"])
        observed = digital_controller(reset, enable, a, b)

        if observed == expected:
            status = "PASS"
            passed += 1
        else:
            status = "FAIL"
            failed += 1

        print(
            f"{row['case_id']} | {reset} | {enable} | "
            f"{a} | {b} | {expected} | {observed} | {status}"
        )

print("-" * 70)
print("Total Passed:", passed)
print("Total Failed:", failed)

print("\nPART 2: VALIDATION TEST CASES")
print("-" * 70)

tests = [
    ("Normal input", (0, 1, 1, 1), 1),
    ("Reset active", (1, 1, 1, 1), 0),
    ("Enable disabled", (0, 0, 1, 1), 0),
    ("Missing input", (0, 1, None, 1), "Missing input"),
    ("Invalid input", (0, 1, 2, 1), "Invalid input")
]

for i, (name, inputs, expected) in enumerate(tests, 1):
    observed = digital_controller(*inputs)
    status = "PASS" if observed == expected else "FAIL"

    print(f"\nTest {i}: {name}")
    print("Inputs:", inputs)
    print("Expected:", expected)
    print("Observed:", observed)
    print("Result:", status)

print("\n" + "=" * 70)
print("VALIDATION COMPLETED")
print("=" * 70)