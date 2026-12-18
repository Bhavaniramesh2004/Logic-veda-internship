# HarvestIQ – Team List of Questions for the Client

**Project:** Kapas Procurement Analytics – HarvestIQ, Release 1.0  
**Client:** Saurashtra Cotton Ginning and Pressing Pvt. Ltd.  
**Prepared:** 18 December 2026  
**Purpose:** Clarifications relating to the BRD, twelve monthly purchase files and report formats.

> **Handling note:** The BRD is marked confidential for the project team. Store this document only in the approved private team repository or approved LogicVeda workspace. Do not publish it in a public repository. Do not upload the raw monthly CSV files: they contain farmer personal information.

## 1. BRD – Business Requirement Document

1. For records where moisture is recorded as **“High”** without a numerical value, what value or treatment should be applied?
2. Should purchases made through brokers be compared with APMC prices in the same way as purchases made directly from farmers?
3. When `DEDUCTION_KG` contains a percentage such as **“1%”**, does this mean one per cent of the purchase weight, or one percentage point of moisture?
4. For purchases recorded at the Gondal factory yard, which APMC market should be used for comparison?
5. The BRD specifies Fine = maximum price, Medium = modal price and Kala = minimum price. How should the other grades present in the files (A, B, C, Avg, Good, Low, Saaf and Stained) be mapped to market prices?
6. If the required market has no published price for a purchase date, should the comparison be shown as unavailable for that date, with the gap recorded?

## 2. Twelve Monthly Purchase Files

The twelve supplied CSV files cover December 2025 to November 2026. A preliminary inspection found 4,235 rows in total, 18 columns in each file, and 56 exact duplicate rows across the combined files. The same 18 column names appear in all twelve files.

1. The `TYPE` field contains `PUR`, `Purchase` and `Kapas Kharidi` for purchase-like transactions. Should all three be treated as kapas purchases?
2. The `TYPE` field also contains a generic `Sale` value, in addition to `Lint Sale` and `Seed Sale`. What does the generic `Sale` label represent, and should it be classified as lint or cottonseed sale?
3. The `MARKET` field includes values such as `Factory gate`, `Gondal yard`, `Gondal`, `Rajkot APMC`, `Rajkot`, `Direct` and `Export`. Which values identify the actual procurement location/market, and which are channel or other labels?
4. How should records with missing values in fields such as `MOISTURE`, `DEDUCTION_KG`, `PAY_DATE`, `MARKET` or `PARTY_CODE` be treated for the relevant calculations?
5. The files contain 56 exact duplicate rows in the preliminary combined-file check. Should every exact duplicate copy be set aside and listed, as stated in the BRD? How should records with the same transaction number but differing details be handled?
6. The `UNIT` field contains `Man`, `Qtl` and `Kg`. If the stated unit conflicts with the BRD's rate-based conversion rule (below ₹3,000 per man; otherwise per quintal), which source should take precedence?
7. The `VARIETY` and `GRADE` columns contain multiple naming variants. Are there approved standard names or mapping rules that should be used, or should the team document and propose the mapping?
8. For percentage entries and numeric entries in `DEDUCTION_KG`, should numeric values always be interpreted as kilograms, with percentage entries handled under the agreed moisture/deduction rule?

## 3. Report Formats

The supplied report-format PDF contains a **Daily Kapas Purchase Register** with Date, Rate (per man), Slip, Farmer code, Weight (kg), Moisture, Deduction, Net and Amount. The BRD also refers to a weekly rate sheet, but that weekly format was not included in the supplied report-format PDF.

1. Could the weekly rate sheet template be provided, or should the team propose a weekly report layout based on the BRD requirements?
2. Should the final daily purchase register preserve the same columns and order as the supplied template?
3. What exact formulas or business definitions should be used for the **Net** and **Amount** columns in the daily register?
4. Should the weekly rate sheet show the company's purchase rate alongside the relevant Rajkot/Gondal APMC benchmark, grade basis and rupee difference?
5. Are there any required summary tables, charts or presentation conventions beyond the daily register, weekly rate sheet, dashboard and findings report described in the BRD?

---

## Preparation and submission record

- **Prepared date:** 18 December 2026
- **Document status:** Prepared for team review and submission.
- **Client-sharing route:** Team's designated SPOC / approved Team Workspace process.
- **Date sent to client:** To be entered only after the document is actually sent.
- **Client response/status:** Pending.

**Important tracking note:** Questions 1–4 in Section 1 are the four open points already listed in Section 15 of BRD v1.0. They are included here so they are visible in the consolidated list; they should not be represented as newly raised questions if they have already been answered. The monthly-file observations are based on a preliminary structural inspection of the supplied CSVs. The original files must remain unchanged, and farmer names and mobile numbers must not be copied into this document or any repository.
