# SWYNEX – Specify Logic

## Project Overview
This project is a simulated digital controller developed using Python.

## Objective
To specify and validate digital controller logic using a truth table.

## Boolean Expression
Y = NOT(reset) AND enable AND input_a AND input_b

## Design Assumptions
- All inputs are binary (0 or 1).
- Reset is active-high and has the highest priority for valid inputs.
- When reset is 1, the output is 0.
- When enable is 0, the output is 0.
- The output is 1 only when reset is 0 and all other inputs are 1.
- The controller is combinational, so no clock is required.
- Missing and invalid inputs are rejected.

## Tools Used
- Python
- VS Code
- Microsoft Excel

## Validation Results
- Total dataset records: 16
- Passed: 16
- Failed: 0
- Dataset pass rate: 100%
- Additional tests: Normal, reset, enable, missing input and invalid input.

## Project Files
- controller.py – Python simulation
- input/ – Original supplied datasets
- output/truth-table.csv – Truth table
- output/validation-results.csv – Validation results
- output/dataset-validation.png – Validation evidence

## How to Run
Open Command Prompt in the project folder and execute:

python controller.py

## Limitations
This is a software-based simulation using binary inputs. Physical hardware and timing behaviour have not been tested.