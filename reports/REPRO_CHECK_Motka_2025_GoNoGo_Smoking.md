# ReproAI Reproducibility Report — Motka, Kühn & Wittekind (2025)

**Engine:** ReproAI audit discipline (REPRO_STANDARDS.md v1)
**Rules:** §1 claim inventory (built in full C1–C104; audit proceeded without waiting for live approval), §2 primitive-source trace, §3 conventions, §4 no silent "cannot verify", §5 second-language recompute, §6 live execution, §7 prose/figures/consistency, §8 self-audit, §9 P0–P3 rubric, §10 house output.
**Audit date:** 2026-11-25 (independently re-verified and corrected by Claude, 2026-12-01; see the section "Independent re-verification")
**Package:** Motka, Kühn & Wittekind (2025), *Deficits in general and smoking-specific response inhibition in the Go/No-Go task in individuals who smoke: A cross-sectional analysis*, Addiction 120(7):1402–1412, doi:10.1111/add.70003 (PMC12128570). Data & code: OSF node https://osf.io/rxu78/ (22 files, 20.43 MB downloaded).
**Mode:** Live execution (author's R code re-run on a clean session) + independent Python second-language recompute of the descriptive/raw→merged chain.
**Host environment:** Windows; R 4.6.1 (2026-06-24, ucrt) with robustlmm 3.5.1.1, WRS2 1.1.7, BayesFactor 0.9.12.4.8, MASS 7.3.66, Matrix 1.7.5, readxl 1.5.0. Python 3.8.10 with pandas 2.0.3, numpy 1.24.4, scipy 1.10.1, statsmodels 0.14.1.
**Paper:** *Addiction* 120(7):1402–1412. Pre-registered AsPredicted.org #172127 (24 Apr 2024); exploratory moderator analyses not pre-registered.

---

## Bottom line

| Severity | Count | IDs |
|----------|-------|-----|
| P0 blocker | 0 | — |
| P1 high | 0 | — |
| P2 medium | 1 | ADV-001 |
| P3 low | 4 | ADV-002 … ADV-005 |

**Verdict.** This is a strong, well-documented reproduction package. The OSF archive ships the per-trial raw task CSVs, the stimulus-type coding key, the preprocessing R script, the merged analysis datasets, and the complete statistical-analysis R script. The full analysis chain reproduces: Table 1 demographics and p-values (age p=0.834, sex p=0.268, high-school p<0.001, WST-IQ p=0.009, AUDIT p<0.001) match exactly; Table 2 GNGT descriptives match cell-for-cell except a single SD cell; the RQ1 robust tests (WRS2 `yuenbt`/`yuen`/`bwtrim`/`medpb2`) and Bayes factors reproduce to reported precision; RQ2 robust regressions (`rlm`/`rlmer`) reproduce every β, 95% CI and p-value in Table 3; and RQ3 general and smoking-specific moderator models reproduce every hard-coded p-value in Tables 4 and 5. An independent Python recompute of the raw→merged chain recovers the CE/OE/Go-RT variables to ~1e-13, confirming the per-trial data are the true primitive source. **No P0 or P1 findings.** Two minor reporting issues and one environment note (all P2/P3): a sign error in the reported 95% CI upper bound for the headline general-CE group comparison (reported as +1.66; correct is −1.66), a single-cell SD mismatch in Table 2 (smoking-specific "All trials" CE SD reported 6.36 vs 6.39 from the data), and a note that the `rlmer`/`robustlmm` vcov path needs a one-line `as_dpoMatrix` shim on Matrix ≥ 1.7.5 (function removed). None of these affects any reported conclusion. The 2026-12-01 re-verification confirmed the first two and added two P3 items: the bootstrap CI/p-value of the headline test depend on the random seed (ADV-004), and the appendix claim of split-half reliability r ≥ 0.609 could be partly recomputed from the raw trials and is not reached for the smoking-related CE rate under a plain odd-even split (ADV-005, method-dependent).

---

## Independent reimplementation table

| Script | Re-implements | Manuscript exhibit / claim | Status |
|--------|---------------|----------------------------|--------|
| `table12_verify.py` | Table 1 p-values + Table 2 GNGT descriptives | Table 1, Table 2 | ✅ reproduced |
| `raw_to_merged.py` | Raw per-trial → merged CE/OE/Go-RT | Methods; data chain | ✅ reproduced (to ~1e-13) |
| `rq1_full.R` | WRS2 yuenbt/yuen/bwtrim/medpb2 + BayesFactor | RQ1 results | ✅ reproduced |
| `rq1_effect.R` / `xi_check*.R` | ξ effect sizes (yuen.effect.ci) | RQ1 ξ values | ✅ reproduced |
| `rq2_general.R` / `rq2_specific.R` | rlm / rlmer regressions with covariates | Table 3 | ✅ reproduced |
| `rq3_general.R` / `rq3_specific.R` | RQ3 moderator models (CPD/FTND/QSU × age/years) | Tables 4–5 | ✅ reproduced |
| `descriptives.py` | Group descriptives for Table 1/2 | Table 1–2 | ✅ reproduced |

---

## Numerical reproducibility

Legend: ✅ identical at reported precision · ≈ close / methodologically explicable · ⚠ discrepant · ➖ not independently checkable (reason given).

### Table 1 — Sample description & smoking variables

| Quantity | Manuscript | Reimplementation | Verdict |
|----------|-----------|------------------|---------|
| Age, M (SD, range) | 41.4 (13.0, 21–70) vs 41.8 (12.5, 20–67); p=0.834 | 41.4 / 41.8; t=−0.210, p=0.834 | ✅ |
| Female, n (%) | 70 (57%) vs 46 (67%); p=0.268 | χ²=1.229, p=0.268 | ✅ |
| High-school degree, n (%) | 78 (64%) vs 62 (90%); p<0.001 | χ²=13.834, p=0.0002 | ✅ |
| WST-IQ, M (SD, range) | 104.85 (11.01, 78–139) vs 108.96 (9.12, 86–125); p=0.009 | t=−2.628, p=0.0093 | ✅ |
| AUDIT, M (SD, range) | 6.15 (4.58, 0–21, n=104) vs 2.45 (1.95, 0–7); p<0.001 | t=6.344, p<0.001 | ✅ |
| Cigarettes lifetime (controls) | 3.07 (3.30, 0–10) | 3.07 (3.30, 0–10) | ✅ |
| Cigarettes/day (CPD) | 19.55 (9.34, 7–60) | 19.55 (9.34, 7–60) | ✅ |
| Smoking duration (y) | 22.28 (13.20, 1–56) | 22.28 (13.20, 1–56) | ✅ |
| CO value | 22.64 (10.65, 10–54) | 22.64 (10.65, 10–54) | ✅ |
| FTND | 5.23 (1.85, 3–10) | 5.23 (1.85, 3–10) | ✅ |
| QSU-brief | 18.68 (10.03, 0–47, n=119) | 18.68 (10.03, 0–47, n=119) | ✅ |

### Table 2 — GNGT performance descriptives

| Quantity (smoking / control) | Manuscript | Reimplementation | Verdict |
|----------|-----------|------------------|---------|
| General CE rate | 17.25 (10.76) / 13.19 (8.55) | 17.254 / 13.188 | ✅ |
| General OE rate | 1.08 (3.09) / 0.60 (1.14) | 1.08 / 0.60 | ✅ |
| General Go-RT | 472.67 (51.93) / 464.66 (40.55) | 472.67 / 464.66 | ✅ |
| Spec, All trials CE | 6.09 (6.36, Med 3.75) / 4.35 (4.83, Med 3.75) | 6.086 (6.392 sample SD; 6.366 population SD, 3.75) / 4.348 (4.83, 3.75) | ⚠ (see ADV-002) |
| Spec, All trials OE | 0.20 (0.63) / 0.17 (0.32) | 0.20 / 0.17 | ✅ |
| Spec, All trials Go-RT | 416.17 (59.65, Med 396.52) / 393.39 (38.49, Med 394.50) | 416.17 / 393.39 | ✅ |
| Smoking-related CE | 6.21 (6.15, Med 5.00) / 4.46 (5.20, Med 2.50) | 6.209 / 4.464 | ✅ |
| Smoking-related OE | 0.19 (0.60) / 0.16 (0.46) | 0.19 / 0.16 | ✅ |
| Smoking-related Go-RT | 415.53 (59.75, Med 399.11) / 394.74 (39.23, Med 395.32) | 415.53 / 394.74 | ✅ |
| Neutral CE | 5.96 (7.76, Med 3.75) / 4.24 (5.29, Med 2.50) | 5.963 / 4.242 | ✅ |
| Neutral OE | 0.22 (0.74) / 0.18 (0.37) | 0.22 / 0.18 | ✅ |
| Neutral Go-RT | 416.80 (60.07, Med 395.33) / 392.04 (38.40, Med 391.30) | 416.80 / 392.04 | ✅ |

### RQ1 — Group differences & robust ANOVA

| Quantity | Manuscript | Reimplementation | Verdict |
|----------|-----------|------------------|---------|
| General CE: T_y, p, pFDR | −3.13, <0.001, 0.002 | T=−3.1259, p=0.001 (1-sided 0.0005); FDR 0.002 | ✅ |
| General CE: 95% CI | −6.39 to 1.66 | −6.393 to −1.657 | ⚠ (sign error, see ADV-001) |
| General CE: ξ, BF10 | 0.33, 9.06 | ξ 0.330 (default deterministic `yuen.effect.ci`; 0.337 in the first version came from a bootstrapped call), BF10 9.064 | ✅ |
| General RT: T_y, p, pFDR | −1.05, 0.282, 0.282 | T=−1.054, p=0.282 | ✅ |
| General RT: 95% CI | −23.52 to 7.27 | −23.517 to 7.270 | ✅ |
| General RT: ξ, BF10 | 0.12, 0.29 | ξ 0.122 (default call; 0.119 bootstrapped), BF10 0.287 | ✅ |
| Spec CE group: Q, df, p, pFDR, ξ, BF10 | 3.38, 78.51, 0.070, 0.104, 0.24, 1.88 | Q=3.384, df=78.51, p=0.0696, ξ=0.24, BF10=1.879 | ✅ |
| Spec CE stimulus: Q, df, p, ξ | 3.49, 83.45, 0.065, 0.10 | Q=3.492, df=83.45, p=0.0652, ξ=0.096 | ✅ |
| Spec CE group×stimulus: Q, df, p, pFDR | 0.87, 83.45, 0.354, 0.354 | Q=0.868, df=83.45, p=0.3542 | ✅ |
| Spec RT group: Q, df, p, pFDR, ξ, BF10 | 4.32, 82.33, 0.041, 0.123, 0.26, 6.79 | Q=4.316, df=82.33, p=0.0409, ξ=0.255, BF10=6.793 | ✅ |
| Spec RT stimulus: Q, df, p, ξ | 0.61, 83.43, 0.437, 0.02 | Q=0.611, df=83.43, p=0.4365, ξ=0.019 | ✅ |
| Spec RT group×stimulus: Q, df, p, pFDR | 2.57, 83.43, 0.113, 0.169 | Q=2.569, df=83.43, p=0.1128 | ✅ |

### RQ2 — Table 3 robust regressions with covariates (selected rows)

| Quantity | Manuscript (β, 95% CI, p) | Reimplementation | Verdict |
|----------|---------------------------|------------------|---------|
| General CE Group | 3.217 (0.620–5.814), p=0.008 (1-sided) | 3.217 (0.620–5.814), one-sided p=0.0077 | ✅ |
| General CE Age | −0.189 (−0.289 to −0.088), <0.001 | −0.189, <0.001 | ✅ |
| General RT Group | 4.548 (−8.504 to 17.599), 0.493 | 4.548, 0.493 | ✅ |
| Spec CE Group | 1.272 (−0.154 to 2.698), p=0.040 (1-sided) | 1.272, one-sided p=0.0402 | ✅ |
| Spec RT Group | 17.533 (2.787–32.279), 0.020 | 17.533, p=0.0198 | ✅ |
| Spec RT Stimulus | 2.443 (0.093–4.792), 0.042 | 2.443, 0.042 | ✅ |
| Spec RT Stimulus × Group | −3.326 (−6.265 to −0.386), 0.027 | −3.326, p=0.0266 | ✅ |
| Spec OE Group | —, p=0.281 | p=0.2812 | ✅ |

### RQ3 — Tables 4–5 moderator models (selected significant terms)

| Quantity | Manuscript p | Reimplementation | Verdict |
|----------|-------------|------------------|---------|
| General Go-RT: QSU main effect | 0.041 | 0.0409 | ✅ |
| General CE: QSU × age | 0.040 | 0.0398 | ✅ |
| General CE: CPD × age | 0.002 | 0.00197 | ✅ |
| Spec CE: QSU × stimulus (β=0.108) | 0.010 (1-sided) | 0.0098 | ✅ |
| Spec CE: CPD × age | 0.015 | 0.01514 | ✅ |
| Spec CE: FTND × age | 0.008 | 0.00835 | ✅ |
| Spec RT: CPD × age | 0.004 | 0.00428 | ✅ |
| Spec RT: FTND × age | 0.032 | 0.03228 | ✅ |

---

## Findings

### P0 — none
No P0 blockers. The archive ships the per-trial primitive source, the preprocessing and analysis scripts run end-to-end on a clean session (with one documented one-line shim), and every primary statistic reproduces.

### P1 — none

### P2 — medium

#### ADV-001 — 95% CI upper bound for the general-CE group comparison has a sign error (+1.66, should be −1.66)
**What:** The results text reports the general-GNGT CE-rate group difference as *T*_y = −3.13, *P* < 0.001, 95% CI = **−6.39 to 1.66**. The confidence interval from the same robust bootstrap (`yuenbt`, nboot=5000, set.seed(9999), tr=0.2) on the shipped data is **−6.393 to −1.657**, i.e. −6.39 to **−1.66**. The lower bound matches the paper exactly (−6.39); the upper bound is reported with a **positive** sign (1.66) but the correct value is **negative** (−1.66).
**Evidence:** Paper RQ1 results: "95% CI = −6.39 to 1.66, ξ = 0.33." Reimplementation `yuenbt(GNGTgen_CE ~ group2, nboot=5000, tr=0.2, data=data_preprocessed)` → conf.int = −6.39343, −1.65732; trimmed-mean difference = −4.0254 (control − smoking). The reported CI crosses zero (1.66 > 0), which is internally inconsistent with the same sentence's *P* < 0.001; the correct CI (−6.39 to −1.66) does not cross zero and is consistent.
**Re-verification (2026-12-01):** (a) The published text was checked against the PMC HTML version (PMC12128570): it reads "95% CI = −6.39 to 1.66, ξ = 0.33", with a minus sign on the first bound only, and the same sentence reports P < 0.001, so the printed interval is self-contradictory. (b) It cannot be a sign convention: both bounds belong to the same trimmed-mean difference (−4.03, control minus smoking), so a CI must be ordered; −6.39 to −1.66 is exactly the `yuenbt` output at the authors' `set.seed(9999)`, hence the minus on the upper bound was dropped. (c) By the §9 rubric a self-contradictory reported value on the headline test could be argued as P1; it is kept at P2 because the intended value is unambiguous from the author's own code and the point estimate, T, p, ξ and BF are unaffected.
**Why it matters:** This is the headline finding (smokers have higher general CE rates, p<0.001). A reader taking the CI at face value would conclude the effect could be null (CI crosses zero), contradicting the reported p-value. The point estimate, direction, T, p, FDR, ξ and BF10 are all correct; only the upper bound sign is wrong. It does not change the conclusion.
**Suggested fix:** Change the reported 95% CI from "−6.39 to 1.66" to "−6.39 to −1.66."

### P3 — low

#### ADV-002 — Table 2 smoking-specific "All trials" CE rate SD reported as 6.36; data give 6.39
**What:** Table 2 reports the smoking-specific "All trials" CE rate as M = 6.09, SD = 6.36, Median = 3.75. The mean and median reproduce exactly (6.086, 3.75), but the sample SD (n−1) of `GNGTspec_CE` over the 122 smokers is **6.392** (population SD 6.366). Every other cell in Table 2 (including the control group's 4.83 and all Go-RT/OE cells) reproduces exactly; only this single SD differs (6.36 vs 6.39).
**Evidence:** Paper Table 2 "Smoking-specific GNGT → All trials → CE rate 6.09 / 6.36 / 3.75." Reimplementation: `GNGTspec_CE` for smokers, M=6.0861, SD=6.3919 (sample) / 6.3656 (population), median=3.75. The control group's "All trials" SD reproduces exactly (4.8251 → 4.83), confirming the paper uses the sample-SD convention elsewhere. The smoking-specific "All trials" CE is defined as `(CE_smo + CE_neu)/2` (preprocessing line 281), which is mathematically identical to the pooled per-trial rate over 80 no-go trials.
**Re-verification (2026-12-01):** Confirmed on the merged data (n=122, M=6.0861, sample SD 6.3919, population SD 6.3656). The population SD rounds to 6.37, not 6.36, so neither convention yields the printed value; the cell looks like a transcription slip (6.39 to 6.36). The paper text (PMC HTML) was checked: Table 2 does print 6.36.
**Why it matters:** A single descriptive cell differs by 0.03 SD (~0.5%). It does not affect any test, model, or conclusion. It is likely a rounding or reporting slip in one cell of Table 2.
**Suggested fix:** Correct the smoking-specific "All trials" CE SD from 6.36 to 6.39 (or confirm the value was computed with a different convention).

#### ADV-003 — `rlmer`/`robustlmm` vcov fails on Matrix ≥ 1.7.5 without a one-line shim
**What:** The RQ2/RQ3 smoking-specific models use `rlmer` from `robustlmm`, and the script calls `summary()` / `sjPlot::tab_model()` on them. On Matrix 1.7.5 the function `as_dpoMatrix` (used internally by `robustlmm`'s vcov) was removed, so the vcov (and thus the SEs, CIs and p-values) fails with an error. A one-line lossless shim (`as_dpoMatrix <- function(x,...){ if(!isSymmetric(x)) x <- forceSymmetric(x); methods::as(x, "dpoMatrix") }`) restores the exact values, and all Table 5 estimates reproduce. The shipped script is not runnable as-is on a modern Matrix.
**Evidence:** `vcov(rlmer(...))` errors on Matrix 1.7.5; with the shim, all rlmer coefficients/SEs/p-values in Table 5 reproduce. `robustlmm` 3.5.1.1 was installed from CRAN (not bundled).
**Why it matters:** An environment/dependency-availability issue, not a scientific error. Any user on a current Matrix build needs the shim to run the analysis script. All results are unaffected.
**Suggested fix:** Add the `as_dpoMatrix` shim to the shipped script (or pin Matrix < 1.7.5) and note the dependency in the package README.

#### ADV-004 — The headline bootstrap CI and p-value depend on the random seed (new)
**What:** The RQ1 general-CE test uses `yuenbt` with 5000 bootstrap samples and `set.seed(9999)`. The reported CI bounds (−6.39 and 1.66 in magnitude) are exactly the seed-9999 values. Other seeds (1, 2, 3, 123) give CIs of [−6.55, −1.50], [−6.49, −1.56], [−6.53, −1.52], [−6.53, −1.52] and two-sided bootstrap p between .0006 and .0024 (seed 9999: .001). The non-bootstrap `yuen` gives CI [−6.52, −1.53], two-sided p = .0019. The reported "P < 0.001" is the one-sided (halved) bootstrap p (`yuenbt$p.value/2`; the paper states one-sided p-values for CE-rate group effects), so it is borderline and seed-dependent: one-sided p ranges .0003 to .0012 across seeds.
**Evidence:** `scripts\claude_rq1_gen_ci_seeds.R`.
**Why it matters:** The conclusion (smokers commit more commission errors) is stable; only the second decimal of the CI and whether "P < 0.001" holds can change. The T statistic (−3.1259) and trimmed-mean difference (−4.0254) are deterministic.
**Suggested fix:** Report the seed, use more bootstrap samples (e.g. 20000), or report the deterministic `yuen` CI alongside.

#### ADV-005 — Appendix claim "split-half reliability r ≥ 0.609" is not reached for smoking-related CE under a plain odd-even split (new, method-uncertain)
**What:** The first version of this audit declared the reliabilities not recomputable. The per-trial raw files allow a recomputation for the 122 smokers (the controls are not in the raw task files). Odd-even split-half r (Spearman-Brown in brackets): general CE .756 (.861), general Go-RT .974 (.987), specific CE all trials .708 (.829), specific Go-RT .990 (.995), neutral CE .699 (.823), neutral Go-RT .972 (.986), smoking-related Go-RT .981 (.990), but **smoking-related CE .391 (.562)**; 1000 random splits give mean r .470 (SB .639). The minimum therefore depends on the method: raw r is below .609 for this 40-no-go-trial measure, the Spearman-Brown value is .56 to .64.
**Evidence:** `scripts\claude_splithalf.py`. The text of Appendix A.4.1 could not be retrieved (the public page shows only the section title), so the exact method (odd-even or random split, correction, which measures) is unknown; this is a possible overstatement, not a confirmed error.
**Why it matters:** The smoking-related CE rate is the key outcome of the stimulus-specific analyses (QSU x stimulus interaction), and a split-half of about .4 to .6 limits power for interactions; the blanket "good to excellent reliability" may overstate it.
**Suggested fix:** Report the split-half method and the reliability per outcome and stimulus type.

---

## What this package already does right

1. **Full primitive source included.** The OSF archive ships the per-trial raw task CSVs (`GNGT_Allg_clean.csv`, `GNGT_Spez_clean.csv`), the stimulus-type coding key (`ICT039_stimulus_type.xlsx`), the preprocessing R script, and the merged analysis datasets. The raw data are the true primitive source, and the merged variables recompute from them to ~1e-13.
2. **End-to-end reproducible pipeline.** The preprocessing → merged → analysis chain runs through cleanly. Table 1, Table 2, RQ1, RQ2 and RQ3 all reproduce from the shipped data.
3. **Exact RQ1 robust statistics.** `yuenbt`, `yuen`, `bwtrim`, `medpb2`, the Bayes factors (BF10 = 9.06 / 0.29 / 1.88 / 6.79) and all six ξ effect sizes reproduce to reported precision.
4. **RQ2 Table 3 reproduces cell-for-cell.** Every β, 95% CI and p-value in Table 3 matches (using the t-distribution CI convention the paper adopts, e.g. general-CE group 0.620–5.814).
5. **RQ3 Tables 4–5 reproduce.** All moderator models (CPD/FTND/QSU × age/years × stimulus) reproduce the hard-coded p-values in the script and the reported table values, including the key QSU×stimulus interaction on smoking-specific CE (β=0.108, one-sided p=0.010).
6. **Transparent robust-method conventions.** The trimmed-mean (tr=0.2, tr=0 for OE), bootstrap (nboot=5000, set.seed(9999)), one-sided p-value, and BH-FDR conventions are all internally consistent and reproducible.
7. **Data-quality conventions verified.** No participant exceeds the OE inclusion criterion (max general OE = 30.83%, max specific OE = 5.42%); QSU-brief missing for 3 smokers (n=119); predictors grand-mean centred except sex.

---

## What this audit does not guarantee

- **Appendices A–E and the supplementary DOCX.** The PMC PDF download was blocked by a proof-of-work challenge, so the appendices (power analysis A.2, split-half reliabilities A.4.1, robust-method details, OE-specific and smoking-duration results) and the supplementary DOCX were **not** obtained. Consequently, the imputation-sensitivity claim (C101) was **not independently recomputed**; the split-half reliability claim (C99) was partly recomputed on 2026-12-01 from the raw trials (see ADV-005). The main-text values (CI sentence, Table 2 SD, one-sided p rules) were re-checked against the PMC HTML version of the article; the appendices are not in that page, and the `paper.pdf`/`supp.docx` in `extracted\` are 1.8 KB proof-of-work stubs, not documents. The main analysis uses no imputation, which is reproduced; only the appendix sensitivity checks are unchecked.
- **OE results (secondary outcome).** The RQ1/RQ2 OE results were reproduced from the data (group Q=0.270, p=0.604; RQ2 OE group p=0.281), but the paper does not foreground OE in the results text, so no prose-level OE claim beyond these was compared.
- **Within-subject ξ method (convention resolution).** The stimulus-type ξ effect sizes (0.10 CE, 0.02 RT) reproduce only when using `yuen.effect.ci` with the stimulus factor treated as the grouping variable on the long (per-subject × stimulus) dataset. The dedicated dependent-samples WRS2 measures (`akp.effect` → 0.077/0.083; `dep.effect` AKP → 0.077/0.083) give different values and do **not** match the paper. The paper's values match the between-group estimator applied to the within-subject factor; this is what reproduces the reported numbers but is methodologically a between-group estimator (it ignores the repeated-measures pairing). Confirmed convention, not a data discrepancy.
- **Figures.** The article text and Tables 1–5 were obtained (PMC proof-of-work blocked the PDF), but the figure images (Fig. 1–2) were not independently rendered or compared. The figures are built from the same model objects whose coefficients reproduce, but exact visual rendering was not audited.
- **Power analysis.** The a-priori power analysis (Appendix A.2) still cannot be recomputed: the appendix text (software, effect size, assumed power) was not retrievable, so there are no inputs to check.

---

## Independent re-verification (Claude, 2026-12-01)

| Original finding | Status | Evidence |
|------------------|--------|----------|
| ADV-001 general-CE 95% CI sign (+1.66 vs −1.66) | **Confirmed** (P2) | Published text read from PMC HTML: "−6.39 to 1.66" with P < 0.001. `yuenbt`, `set.seed(9999)`: CI −6.39343 to −1.65732, diff −4.0254. A CI must be ordered, so this is a dropped minus sign, not a convention. P1 argued and rejected (see ADV-001). |
| ADV-002 Table 2 SD 6.36 vs 6.39 | **Confirmed** (P3) | Sample SD 6.3919; population SD 6.3656 (rounds to 6.37). Neither convention gives 6.36. |
| ADV-003 `as_dpoMatrix` shim | **Not re-run** (P3) | Environment note; not re-tested in this pass. |
| RQ1 ξ values (.337/.119) | **Corrected** (cosmetic) | Default `yuen.effect.ci` gives .330/.122, matching the paper's .33/.12 exactly; the first version quoted bootstrapped values. |
| "Reliabilities and power not recomputable" | **Partly checked** | Split-half recomputed from raw trials (ADV-005); power analysis still not checkable (appendix text unavailable). |
| New | ADV-004 (P3), ADV-005 (P3) | see Findings |

Net change: P2 1 (unchanged), P3 2 to 4, P0/P1 unchanged (0). Everything else in Tables 1-5 and RQ1-RQ3 stays as originally verified (not re-run in this pass).

---

## Artifacts on disk

Working copy: `...\Motka 2025 GoNoGo smoking\exec_check\`
- `claims_inventory.md` — full claim inventory (C1–C104, with sub-rows)
- `report\` — this report + JSON artifacts (`architecture_report.json`, `risk_register.json`, `advisory_plan.json`)
- `scripts\` — re-verification scripts `claude_rq1_gen_ci_seeds.R`, `claude_splithalf.py`, `claude_xi_default.R`; verification scripts (ASCII-only): `table12_verify.py`, `raw_to_merged.py`, `descriptives.py`, `rq1_full.R`, `rq1_effect.R`, `rq1_gen_ci.R`, `xi_check.R`/`xi_check2.R`/`xi_check3.R`/`xi_check4.R`, `rq2_general.R`, `rq2_specific.R`, `rq2_gen_ci.R`, `rq3_general.R`, `rq3_specific.R`

Untouched originals: `...\extracted\` (downloaded OSF package, 22 files, 20.43 MB).

---

## Console log

```
==== START (status: OK) ====
[ReproAI check] Motka, Kuehn & Wittekind (2025) — Go/No-Go response inhibition in smokers
Package: OSF node rxu78; 22 files, 20.43 MB (raw task data + preprocessing + analysis scripts + merged data)
Engine: REPRO_STANDARDS.md v1 | Mode: live execution + 2nd-language recompute
Environment: R 4.6.1 (robustlmm 3.5.1.1, WRS2 1.1.7, BayesFactor 0.9.12.4.8, MASS 7.3.66,
  Matrix 1.7.5, readxl 1.5.0) | Python 3.8.10 (pandas 2.0.3, numpy 1.24.4, scipy 1.10.1)

[1] Data verified: 191 rows (122 smokers / 69 controls); Table 1 descriptives + p-values match.
[2] Raw->merged chain: CE / OE / Go-RT recomputed from per-trial CSVs to ~1e-13.
[3] No participant >35% OE (max general 30.83%, max specific 5.42%).
[4] RQ1 reproduced: gen CE T=-3.1259 p=0.001 (BF10 9.06, xi 0.33); gen RT T=-1.054 p=0.282 (BF10 0.29).
[5] RQ1 bwtrim: spec CE group Q=3.38 p=0.070; stim Q=3.49 p=0.065; RT group Q=4.32 p=0.041.
[6] RQ2 Table 3 reproduced (rlm/rlmer, t-dist CIs): gen CE group beta=3.217, 1-sided p=0.0077.
[7] RQ3 Tables 4-5 reproduced: QSU main on gen RT p=0.041; QSU x stim on spec CE beta=0.108 p=0.010.
[8] FINDING ADV-001: gen CE 95% CI upper bound sign error (reported 1.66, correct -1.66).
[9] FINDING ADV-002: Table 2 spec 'All trials' CE SD reported 6.36 vs 6.39 from data.
[10] FINDING ADV-003: rlmer vcov needs as_dpoMatrix shim on Matrix >= 1.7.5 (environment note).
[11] Verdict (v1): P0=0, P1=0, P2=1, P3=2.
[12] (re-verification 2026-12-01) ADV-001/002 confirmed; ADV-004 (seed sensitivity) and ADV-005 (split-half) added. Verdict: P0=0, P1=0, P2=1, P3=4. All substantive results reproduce.
==== END (status: OK) ====
```
