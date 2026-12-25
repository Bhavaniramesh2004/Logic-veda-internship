# HarvestIQ — Unit Conversion and Farmer Data Privacy

**Author:** Michael Andoh
**Project:** HarvestIQ Phase 1
**Week:** 2 — Load and Validate Files

## 1. Objective

The purpose of this task is to standardize cotton purchase
quantities into kilograms and protect farmer information
through consistent identifier codes.

## 2. Unit Conversion Rules

Kilograms (kg) are the standard unit of measurement.

| Original Unit | Conversion Factor | Example |
|---------------|-------------------|---------|
| Man | Multiply by 20 | 10 Man = 200 kg |
| Qtl | Multiply by 100 | 5 Qtl = 500 kg |
| Kg | Multiply by 1 | 250 Kg = 250 kg |

The standardized quantity is stored in quantity_kg.

## 3. Data Validation

The conversion script checks for:

- Missing quantities
- Negative or zero quantities
- Unrecognized measurement units
- Nonnumeric quantities
- Inconsistent capitalization and spacing

Invalid records are flagged for further review.
Original input data remains unchanged.

## 4. Farmer Data Privacy

Farmer identifiers are replaced using a consistent
code mapping.

The same farmer receives the same code across transactions
when the same mapping is used.

The privacy function restricts its output to:

- farmer_code
- quantity_kg
- privacy_valid

Personal information, including farmer names, phone
numbers and addresses, is excluded from this output.

Actual identifier mappings must remain in an approved
private location outside the public repository.

## 5. Implementation

The following Python scripts were developed:

- src/standardize_units.py
- src/privacy_checks.py
- tests/test_standardization.py

## 6. Automated Testing

Seven automated tests were executed using Python's
unittest framework.

| Test | Result |
|------|--------|
| Unit conversion | Passed |
| Invalid measurement unit | Passed |
| Negative quantity | Passed |
| Personal information exclusion | Passed |
| Consistent farmer codes | Passed |
| Missing farmer mapping | Passed |
| Row count preservation | Passed |

Test command:

python -m unittest discover -s tests -v

All seven tests passed using fictional sample data.

## 7. Remaining Verification

The implementation requires validation against the
authorized monthly transaction files.

Final verification must include:

- Reconciliation of transaction counts
- Confirmation of farmer code mappings
- Review of conflicting measurement units
- Inspection of logs, output files and repository
  files for personal information