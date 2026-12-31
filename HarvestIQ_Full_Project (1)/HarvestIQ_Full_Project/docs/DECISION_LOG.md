# HarvestIQ Decision Log

| ID | Topic | Current treatment | Status |
|---|---|---|---|
| D-01 | Standard moisture | 8% basis | Confirmed |
| D-02 | Moisture High | Use 12%, retain flag | Confirmed |
| D-03 | Broker purchases | Include; show 1% commission separately, not in purchase price | Confirmed; amount field basis needs checking |
| D-04 | `1%` deduction | 1% of gross weight | Confirmed |
| D-05 | Gondal yard | Compare with Gondal APMC | Confirmed |
| D-06 | Factory gate | Compare with Rajkot APMC | Confirmed |
| D-07 | Average paid | Quantity-weighted per 20 kg | Confirmed |
| D-08 | Rajkot comparison | APMC modal price | Confirmed for requested daily sheet |
| D-09 | Fractional moisture | BRD says each full percentage point; code uses floor rule | Confirm client agrees |
| D-10 | `DEDUCTION_KG` overlap | Keep separate from moisture deduction; do not double apply | Open |
| D-11 | Broker amount basis | Determine whether AMOUNT includes commission before any adjustment | Open |
| D-12 | Missing market day | Do not fill; report unmatched | Proposed; confirm |
| D-13 | Grade mapping | Fine=max, Medium=modal, Kala=min; other grades pending | Open |
| D-14 | Unknown market label | Do not guess APMC | Open |
| D-15 | Rate basis | Apply BRD threshold (<3000 per Man, otherwise per Qtl), flag inferred basis | Confirm with sample reconciliation |
| D-16 | Daily sheet delivery | Channel and access not yet confirmed | Open |
