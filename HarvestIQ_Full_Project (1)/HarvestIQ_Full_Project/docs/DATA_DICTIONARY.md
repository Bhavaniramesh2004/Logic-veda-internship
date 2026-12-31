# Data Dictionary (generated fields)

- `source_file`, `source_row_number`, `source_row_id`: traceability back to source.
- `TXN_DATE_CLEAN`: parsed transaction date.
- `GROSS_KG`: quantity converted to kg.
- `MOISTURE_PCT`: numeric moisture; `High` -> 12.
- `MOISTURE_HIGH_ASSUMED`: flag for High assumption.
- `MOISTURE_DEDUCTION_PERCENT`: completed percentage points above 8.
- `MOISTURE_DEDUCTION_KG`: calculated moisture deduction.
- `MOISTURE_NET_KG`: gross less moisture deduction.
- `RATE_BASIS_INFERRED`: inferred per-Man or per-quintal basis using BRD threshold.
- `RATE_PER_QUINTAL`: rate converted to ₹/quintal.
- `COMPARISON_MARKET`: Rajkot or Gondal mapping where known.
- `PURCHASE_RATE_PER_QUINTAL_NET`: amount/net quantity if amount available, else converted rate.
- `DEDUCTION_KG_PARSED`: parsed operational deduction, kept separate pending confirmation.
