# SWYNEX Task 04 – Security Remediation Report

## Project Overview

This project performs a defensive security review of a synthetic practice dataset and generates a prioritized remediation review queue.

The objective is to identify events requiring further investigation, recommend corrective actions, and define retesting procedures.

## Project Structure

```text
SWYNEX_Task_04_Remediation_Report/
│
├── input/
│   ├── practice-data.csv
│   ├── invalid-practice-data.csv
│   ├── data-dictionary.csv
│   └── validation-template.csv
│
├── output/
│   └── remediation_review_queue.csv
│
├── evidence/
│   ├── 01_Remediation_Analysis.png
│   ├── 02_T02_Missing_Input.png
│   └── 03_T03_Constraint_Violation.png
│
├── report/
│   └── Remediation_Memo.txt
│
├── src/
│   └── remediation_analysis.py
│
└── README.md
```

## Tools and Technologies

- Python 3
- CSV data processing
- Visual Studio Code
- PowerShell
- Git and GitHub

## Input Dataset

- File: `practice-data.csv`
- Total records: 24
- Fields: 6
- Dataset type: Synthetic practice data

## Analysis Results

| Priority | Review Candidates |
|---|---:|
| Priority 1 | 2 |
| Priority 2 | 10 |
| Priority 3 | 2 |
| **Total** | **14** |

### Priority 1 Events

- EVENT-0004 – LAB-02 – Consultation
- EVENT-0022 – LAB-02 – Installation

Both are high-severity events with an allow decision and require immediate investigation.

## How to Run

Open PowerShell in the project folder and execute:

```powershell
python src/remediation_analysis.py
```

The program validates the input data, applies priority-based review rules, and generates:

`output/remediation_review_queue.csv`

## Validation Testing

| Test ID | Test Case | Result |
|---|---|---|
| T01 | Normal input | PASS |
| T02 | Missing input | PASS |
| T03 | Invalid severity | PASS |

## Evidence

Screenshots of analysis execution and validation tests are stored in the `evidence` folder.

## Remediation Recommendations

1. Investigate high-severity events that were allowed.
2. Verify access permissions and security configurations.
3. Review authentication and system logs.
4. Monitor suspicious activities.
5. Retest after corrective actions.

## Assumptions and Limitations

- Only synthetic practice data was used.
- No production systems or real accounts were accessed.
- Review candidates are not confirmed security incidents.
- Recommendations are based on available dataset information.
- Further investigation is required to confirm security incidents.

## Conclusion

The project successfully analysed 24 synthetic security records and generated 14 prioritized review candidates.

The report provides defensive remediation recommendations and a validation approach for future retesting.

**Project:** SWYNEX Security Analyst Internship – Task 04  
**Role:** Security Analyst