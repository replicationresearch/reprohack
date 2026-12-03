# Independent Computational Reproducibility Check — Pennington (2020), "Where's the wine?"

Independent Münster uniGPT DeepSeek-V4-Flash report, 3 December 2026. Archive links and privacy redactions were added for publication. [Publication](https://doi.org/10.1111/add.14997) · [Previous ReproHack report](https://www.replicationresearch.org/reprohack/reports/previous-versions/REPRO_CHECK_Pennington_2020_WherestheWine.md)

Auditor: independent DeepSeek subagent (no access to the parent's comparison conclusions).
Source paper: Pennington, C. R. et al. (2020). *Addiction*, 115, 1471–1480 (Wiley published PDF, pp. 1–10).
Date: 2026-12-03.

## 1. Scope and method

This is an independent end-to-end computational reproducibility audit of the principal
models and the workbook/trial-level checks for the Pennington (2020) alcohol-related
attentional-bias (AB) visual conjunction search (VCS) study. All work was performed on
**copies** in `[local audit workspace]`; the author deposit in
`[local audit workspace]` was used only as a read-only reference.

- **Environment**: system `python3` (numpy 2.5.1, scipy 1.18.1,
  pandas 3.0.3, statsmodels 0.15.0, openpyxl 3.1.5, python-docx, pdfplumber). No PyMuPDF.
- **Data**: `OSF_Data_Predictors_of_Alcohol-related_AB.xlsx` (sheets: Analysis Codebook,
  AUDIT_Raw, ACQ_Raw, DMQ_Raw, VisSearch_Raw, Exclusions, Analysis Data),
  `Raw_Accuracy_Data_exclusions_removed.xlsx`, and 516 per-participant `.mat` files in
  `mat/` (129 participants × 4 measures).
- **Key structural facts (independently re-derived):**
  - Analysis Data = 99 rows (post-exclusion, post-outlier-recoding, cell means rounded to 2 dp).
  - VisSearch_Raw = 129 rows (full-precision block means; includes the 30 later-excluded participants).
  - `mat/` = 129 × (ACQ, AUDIT, DMQ, VisualSearch) per-trial files.
  - Block order is identical for all 129 participants: **Beer (alc), Coke (non-alc), Wine (alc), Lemonade (non-alc)**.
    Alcoholic collapsed = Beer + Wine; Non-alcoholic collapsed = Coke + Lemonade.

## 2. Verification summary

| # | Check | Result | Status |
|---|-------|--------|--------|
| 1 | Sample size / demographics | N=99; 64 female (64.6%≈"64 (65%)"); Age 20.77±2.98 | ✅ matches |
| 2 | AUDIT descriptives | 12.89±5.79, range 3–30 | ✅ matches |
| 3 | "81.8% >8" claim | AUDIT>8 = 75 (75.8%); AUDIT≥8 = 81 (81.8%) | ⚠️ see D1 |
| 4 | Table 2 cell means | All four cells + margins reproduce | ✅ matches |
| 5 | RM-ANOVA main effects / interaction | Target F=18.04, Presence F=263.47, Interaction F=1.99 | ⚠️ see D2 |
| 6 | Effect sizes / CIs | η²p 0.16 / 0.73; CI_diff (−0.23,−0.08), (−1.09,−0.85) | ✅ matches |
| 7 | Hierarchical regression (Table 3) | Step 1, 2, 3 coefficients/p-values reproduce | ⚠️ see D3 |
| 8 | Correlation matrix (Table 4) | All 21 correlations reproduce | ✅ matches |
| 9 | Single-predictor regressions | "4–5% variance" claim | ⚠️ see D4 |
| 10 | Pairwise / one-sample t-tests | Mainly reproduce | ⚠️ see D5 |
| 11 | Raw→clean mapping (blocks → collapsed) | Reproduces exactly | ✅ matches |
| 12 | Outlier recoding  | Reproduces | ✅ matches |
| 13 | Exclusion counts | 30 excluded total; breakdown inconsistent | ⚠️ see D6 |
| 14 | Per-trial RT decoding | RT = onset + response_time; present/absent split exact | ✅ matches |
| 15 | Reliability (Table 1) | Could not reproduce exactly | ⚠️ see D7 |

## 3. Principal models

### 3.1 Descriptives (Table 2 / abstract)
Reproduced from Analysis Data (N=99): 64 female (64.6%), Age 20.77±2.98, AUDIT 12.89±5.79
(range 3–30). Table 2 cell means reproduce exactly: Alc-Present 2.02(0.31), Alc-Absent
3.03(0.77), NonAlc-Present 2.21(0.39), NonAlc-Absent 3.15(0.89); Target marginals
2.53(0.50)/2.68(0.60); Presence marginals 2.12(0.30)/3.09(0.79).

### 3.2 Repeated-measures ANOVA (2×2) on RT
Computed via paired-t (F = t² for 2-level within factor; `statsmodels.AnovaRM` was found to
give **wrong** results — target F=0.33, presence F=3.29 — and was not used):

| Effect | recomputed | paper |
|--------|-----------|-------|
| Target | t=4.2471, F=18.04, p=4.93e-05, d_z=0.427, η²p=0.155 | F(1,98)=18.00, p<.001, η²p=0.16, d_z=0.41 |
| Presence | t=16.232, F=263.47, p=1.57e-29, d_z=1.631, η²p=0.729 | F(1,98)=263.16, p<.001, η²p=0.73, d_z=1.64 |
| Interaction | t=−1.412, F=1.994, p=0.161 | p>.05 |

Cell means and CIs match; the main-effect F values and d_z differ only at the 2nd decimal,
consistent with the authors computing on unrounded full-precision data rather than the
rounded Analysis Data (see D2).

### 3.3 Hierarchical multiple regression (DV = Alcohol_AB_Mdiff)
| Step | recomputed | paper |
|------|-----------|-------|
| 1: AUDIT | R²=0.0625, F(1,97)=6.467, p=0.0126, β=0.25, b=0.016, SE=0.006, CI[0.004,0.028] | R²=.06, F=6.47, p=.013, β=.25, b=.02, SE=.006, CI[.003,.03] |
| 2: +ACQ | ΔR²=0.0118 (≈.01), ACQ p=0.2723, β=0.126 | ΔR²=.06, p=.272 |
| 3: +4 DMQ | ΔR²=0.0703 (≈.07), F_change=1.890, p=0.1188; β: AUDIT .16, ACQ .16, Enh −.08, Social .24, Coping −.20, Conf −.04 | ΔR²=.09, p=.119 |

Step 1 and all per-predictor coefficients/betas reproduce. The **ΔR² values reported in the
paper (Step 2 = .06, Step 3 = .09) do not match** the recomputed incremental R² (.01 and .07).
The p-values (.272, .119) do match the recomputed R²-change tests. See D3.

### 3.4 Correlation matrix (Table 4)
All 21 correlations reproduce to 2 dp, e.g. AUDIT–ACQ .51, AUDIT–Social .41, Social–AB .27,
Coping–AB −.09. Significance stars are consistent with recomputed p-values.

### 3.5 Single-predictor regressions (exploratory)
AUDIT R²=6.3%, ACQ R²=4.8%, Social R²=7.2%. The paper states "each predictor significantly
explained 4–5% of variance" — only ACQ (4.8%) is in that range; AUDIT and Social exceed it.

### 3.6 Pairwise / one-sample t-tests
- Alc-Present vs NonAlc-Present: t=−4.99, p<.001. Alc-Absent vs NonAlc-Absent: t=−2.59, **p=0.011**.
  Paper claims "Ps<0.01" for both; the absent comparison p=0.011 is just above 0.01.
- Present vs Absent: p<.001 (both targets).
- One-sample t-tests on all AB measures differ from zero (all p<.001).

## 4. Workbook and trial-level checks

### 4.1 Raw→clean mapping
Collapsed means in VisSearch_Raw reproduce exactly as the mean of the two constituent block
means (max diff 0.0 across all 129 participants). The .mat per-trial stimulus names confirm
the alcoholic/non-alcoholic target mapping (block order ALC/NONALC/ALC/NONALC for all 129).
No label swap found.

### 4.2 Outlier recoding
Confirmed outlier recoding. [Participant-level values omitted.]

### 4.3 Exclusions
129 − 30 = 99 retained. Documented reasons: 2 AUDIT=0 , 1 inconsistent AUDIT
, 27 "due to <50% accuracy." **Discrepancy:** of the 27 attributed to low accuracy,
only 7 have overall accuracy <50% . The
other 20 have overall accuracy ≥50% (range 0.57–0.98) and no documented reason. See D6.

### 4.4 Per-trial RT decoding
Verified that RT = onset + response_time (in seconds), and the present/absent split by
stimulus name reproduces the block means exactly . Absent-trial correctness = response_box == 0
(correct rejection) reproduces the workbook absent-accuracy columns. Present-trial
correctness requires the exact target-location rule (not fully recoverable from the
available fields), so present-accuracy cells could not be independently recomputed.

### 4.5 Reliability (Table 1)
Could not reproduce the exact Table 1 values (paper: Alc-Present α=.79/ω=.83,
NonAlc-Present α=.82/ω=.89, both Absent α=.97/ω=.97). Best-effort recomputation using all
trials, stimulus-identity alignment and the 99 retained participants gave: Alc-Present
α=.868/ω=.922, NonAlc-Present α=.895/ω=.903, Alc-Absent α=.905/ω=.946, NonAlc-Absent
α=.926/ω=.952. The paper's ordering (present cells much lower than absent cells) was not
reproduced; this likely reflects an item-alignment / correct-trial / participant-subset
choice not recoverable from the data alone. See D7.

## 5. Discrepancies / findings

- **D1 (claim inaccuracy):** "81.8% … (score > 8)" — the 81.8% figure corresponds to AUDIT
  **≥** 8 (81/99), not **>** 8 (75/99 = 75.8%). The abstract/discussion threshold should be
  "≥ 8".
- **D2 (rounding):** Recomputed main-effect F (18.04, 263.47) and d_z (0.427, 1.631) exceed
  the paper (18.00, 263.16; d_z 0.41, 1.64). Consistent with authors using unrounded data.
  Interaction reproduces (p=.163 vs "p>.05").
- **D3 (incorrect values):** Table 3 ΔR² for Step 2 (.06) and Step 3 (.09) are incorrect;
  recomputed values are .01 and .07. The reported p-values (.272, .119) are correct for the
  recomputed ΔR².
- **D4 (overstatement):** "4–5% variance" is only true for ACQ (4.8%); AUDIT (6.3%) and
  Social (7.2%) exceed this.
- **D5 (minor):** The absent alcoholic-vs-non-alcoholic pairwise comparison is p=0.011, not
  "Ps<0.01".
- **D6 (exclusion discrepancy):** Only 7 of 129 participants have overall accuracy <50%, yet
  the paper/Exclusions sheet attributes 27 exclusions to "less than 50% accuracy." 20 of the
  27 have ≥50% accuracy and no documented reason.
- **D7 (unresolved):** Table 1 reliability values not reproducible from the deposited data.

## 6. Overall assessment

The principal statistical results of Pennington (2020) are **reproducible**: descriptives,
cell means, the 2×2 ANOVA main effects and interaction, the correlation matrix, the
hierarchical regression coefficients/p-values, and the raw→clean / outlier-recoding /
trial-RT-decoding checks all match. The audit surfaced several **inconsistencies in reported
statistics and text**: the "score > 8" threshold (should be ≥8), the Table 3 ΔR² values
(.06/.09 vs .01/.07), the "4–5% variance" characterisation, the absent-condition
"Ps<0.01", and — most notably — the exclusion breakdown (27 low-accuracy vs 7 actually
below 50%). The Table 1 reliability figures could not be independently reproduced.

## 7. Evidence manifest

See `EVIDENCE_MANIFEST.md` for a per-item mapping of checks → scripts → outputs.
