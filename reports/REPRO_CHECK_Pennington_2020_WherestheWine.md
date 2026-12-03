# Reproducibility check — Pennington et al. (2020), Where’s the wine?

**Publication-package audit, 3 December 2026.** An independent DeepSeek V4 Flash agent ran the package check through the University of Münster’s uniGPT endpoint in OpenCode. It followed ReproAI Step 3 and used Python 3.14.6 with NumPy 2.5.1, SciPy 1.18.1, pandas 3.0.3, statsmodels 0.15.0 and openpyxl 3.1.5. The article appeared in *Addiction*, 115(9), 1650–1659. Locators use the Wiley PDF’s printed pages 1–10. Both Wiley supplements are byte-for-byte identical to the archived OSF files. [Article](https://doi.org/10.1111/add.14997) · [Wiley supplements](https://onlinelibrary.wiley.com/doi/suppl/10.1111/add.14997) · [OSF deposit](https://osf.io/46sn8/) · [Runbook and standards](https://github.com/replicationresearch/initialcheck/tree/52d7e4d5981cb95a33e068d84574db38ad9b5e29)

[Previous ReproHack report](previous-versions/REPRO_CHECK_Pennington_2020_WherestheWine.md)

## Bottom line

The principal reaction-time ANOVA and AUDIT regression reproduce closely from the analysis workbook. The printed AUDIT threshold, model-fit changes and exploratory variance statement disagree with the calculations. The editorial verification also recovered the stated accuracy exclusions using the eight trial-cell accuracies.

| Severity | Count | Findings |
| --- | ---: | --- |
| P0 blocker | 0 | |
| P1 high | 0 | |
| P2 medium | 3 | D1, D3, D4 |
| P3 low | 2 | D2, D5 |

## 1. Scope and method

The analysis workbook contains 99 retained participants. The raw workbook contains 129 participants, and the deposit includes 516 recordings across four file types. DeepSeek examined copies of the workbooks and the trial files. The workbook averages beer and wine for alcohol targets and cola and lemonade for non-alcohol targets. The trial files include a block-order field for mapping positions back to stimuli.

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
| 12 | Outlier recoding for two participants | Reproduces | ✅ matches |
| 13 | Exclusion counts | 30 excluded total, including 27 recovered by the trial-cell rule | ✅ see D6 |
| 14 | Per-trial RT decoding | RT = onset + response_time; present/absent split exact | ✅ matches |
| 15 | Reliability (Table 1) | All-trial fit uses a different analysis sample from S2 | Unverified in this run |

## 3. Principal models

### 3.1 Descriptives (Table 2 / abstract)
Reproduced from Analysis Data (N=99): 64 female (64.6%), Age 20.77±2.98, AUDIT 12.89±5.79
(range 3–30). Table 2 cell means reproduce exactly: Alc-Present 2.02(0.31), Alc-Absent
3.03(0.77), NonAlc-Present 2.21(0.39), NonAlc-Absent 3.15(0.89); Target marginals
2.53(0.50)/2.68(0.60); Presence marginals 2.12(0.30)/3.09(0.79).

### 3.2 Repeated-measures ANOVA (2×2) on RT
DeepSeek squared the paired-contrast *t* statistics to recover the within-participant *F* statistics. These results use the rounded Analysis Data worksheet.

| Effect | recomputed | paper |
|--------|-----------|-------|
| Target | F=18.04, p=4.93e-05, d_z=0.427, η²p=0.155 | F(1,98)=18.00, p<.001, η²p=0.16, d_z=0.41 |
| Presence | F=263.47, p=1.57e-29, d_z=1.631, η²p=0.729 | F(1,98)=263.16, p<.001, η²p=0.73, d_z=1.64 |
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

Collapsed means in the raw worksheet match the average of the two constituent stimulus-block means for all 129 participants. This checks condition aggregation within the workbook. The trial files record the order in which the four stimulus blocks were presented. DeepSeek traced four extreme RT replacements involving two participants, and verified the recorded RT transformation and the absent-trial rule. The trial check did not establish the correct target box for every present trial.

### Exclusion rule

Of 129 participants, 99 entered the main analysis. Twenty-seven of the 30 excluded participants had accuracy below 50% in at least one of the eight stimulus-by-presence cells. All 27 were excluded, and none of the 99 retained participants met that condition. Averaging over all eight cells first gives seven participants below 50%, which accounts for the apparent discrepancy in the initial independent run. The two non-drinking exclusions and the inconsistent AUDIT response account for the remaining three. Final S1 and the workbook supply the exclusion context.

### Reliability

DeepSeek’s exploratory reliability fit included all trials for the 99 retained participants, yielding four alpha estimates between .868 and .926. S2 specifies a different sample for each estimate, restricted to participants with complete correct responses. The published reliability estimates remain unverified in this run. The all-trial calculation does not test the S2 estimator.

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
- **D6 (resolved during verification).** The eight-cell rule recovers exactly 27 exclusions for low accuracy. The whole-task average produces a different count.
- **D7 (coverage limit).** The exploratory all-trial fit did not use S2’s complete-correct-trial reliability rule.

The numerical checks use the deposited analysis labels. They do not independently establish the item-to-subscale semantics of the drinking-motive scores.
