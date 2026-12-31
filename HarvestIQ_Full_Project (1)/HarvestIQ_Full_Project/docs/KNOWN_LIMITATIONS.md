# Known limitations before production use

- Agmarknet column labels vary; inspect the download and adjust the alias map.
- Grade mapping for grades other than Fine/Medium/Kala requires client approval.
- `compare.py` currently uses modal price for all rows; grade-specific min/max mapping must be implemented after the market row structure and approved mappings are confirmed.
- Broker commission handling is not automatically adjusted because the source amount basis must be verified.
- Operational deduction is parsed but not subtracted from net quantity pending client confirmation about overlap with moisture deduction.
- Row audit marks exact duplicates as candidates for set-aside; duplicates must be reviewed with reason and not silently deleted.
- The initial pipeline is a working foundation, not a client-approved final result. Validate against hand-calculated sample rows and the BRD before release.
