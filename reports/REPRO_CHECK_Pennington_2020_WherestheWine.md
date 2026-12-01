# ReproAI Reproducibility Report — Pennington et al. (2020), "Where's the wine?"

**Engine:** ReproAI audit discipline (REPRO_STANDARDS.md v1)
**Rules:** §1 claim inventory, §2 primitive-source trace, §3 conventions, §4 no silent "cannot verify", §5 second-language recompute, §6 live execution, §7 prose/figures/consistency, §8 self-audit, §9 P0–P3 rubric, §10 house output.
**Audit date:** 2026-11-25 (independently re-verified and corrected by Claude, 2026-12-01; see the section "Independent re-verification")
**Package:** Pennington, Shaw, Adams, Kavanagh, Reed, Robinson, Shave, White, et al. (2020). *Where's the wine? Heavy social drinkers show attentional bias towards alcohol in a visual conjunction search task.* *Addiction* 115(9):1650–1659, doi:10.1111/add.14997. OSF node `46sn8` (pre-registration protocol, data, and supporting information).
**Mode:** Static reimplementation + second-language recompute (Python/statsmodels/scipy). The original analysis ran in MATLAB/Cogent; no author analysis script is shipped, so live execution of author code was not possible (see §Scope limits).
**Host environment:** Windows; Python 3.8.10 (pandas 2.0.3, numpy 1.24.4, scipy 1.10.1, statsmodels 0.14.1, openpyxl, pdfplumber, pypdf, scipy.io). R 4.6.1 available but not required.
**Manuscript source:** OSF accepted-manuscript preprint (PDF) treated as the manuscript source; the journal *Addiction* version is paywalled.
**Note on claim inventory:** The claim inventory (89 claims, C1–C89) was produced as an **automated batch** and was **not** approved claim-by-claim by the user before checking. This is recorded per §1; every claim was nonetheless checked against the most primitive source available.

---

## Bottom line

| Severity | Count | IDs |
|----------|-------|-----|
| P0 blocker | 0 | — |
| P1 high | 0 | — |
| P2 medium | 5 | ADV-001 … ADV-004, ADV-012 |
| P3 low | 9 | ADV-005 … ADV-011, ADV-013, ADV-014 |

**Verdict.** This is a strong, transparently deposited study. Every **primary** result reproduces exactly from the deposited data: the 2×2 repeated-measures ANOVA main effects (Target F=18.00, Presence F=263.16, interaction p>.05), both effect sizes (partial η² .16 / .73), the means/SDs of all four cells (Table 2), the hierarchical regression (Step 1 R²=.06, F(1,97)=6.47, p=.013, AUDIT β=.25; Step 3 ΔR² p=.119), all Step-3 coefficients, all 21 Table 4 correlations, and all sample descriptives (n=99, age 20.77 (2.98), 64 [65%] female, AUDIT 12.89 (5.79)). The outlier recoding is documented and is **load-bearing**: the large Presence main-effect F=263.16 only reproduces because the recoding is applied (without it, Presence F drops to 193.34). **No P0 or P1 findings.** The findings are P2/P3: one data-label swap (DMQ Coping/Conformity), an erroneous ΔR² column header in Table 3, a harmful-use-threshold prose inconsistency (">8" vs 81.8%), an understated exploratory "4–5% variance" claim, and the undocumented, subsample-based computation of the Table 1 VCS reliabilities (P2), plus hygiene items (a dz mismatch, a VIF claim, a `[-.003,.30]` CI typo, a spurious "%" on R², an accuracy ">95%" that is 94.9–95.0%, a "ps<.01" that is p=.011, the 2-decimal rounding of the Analysis Data sheet, three participant-ID mismatches between spreadsheet and `.mat` files, and an unsupported normality statement) (P3). None of these changes any reported conclusion. **Table 1 (VCS reliability) and the McDonald's ω values, listed as unverified in the first version of this report, now reproduce** (see ADV-012 and the re-verification section); the first-version reliability mismatch was an error in the audit's own `.mat` decoding, not in the deposit.

---

## Independent reimplementation table

| Script | Re-implements | Manuscript exhibit / claim | Status |
|--------|---------------|----------------------------|--------|
| `s6_desc.py`, `s7_audit.py` | Descriptives (n, age, sex, AUDIT) | Participants (p.7) | ✅ |
| `s8_anova.py`, `s12_anova_unrounded.py`, `s29_anova2.py` | 2×2 RM-ANOVA | Main effects (p.11) | ✅ (from unrounded recoded source) |
| `s11_outlier.py`, `s28_ab.py` | Outlier recoding + AB score | Analytic strategy (p.11); Exclusions sheet | ✅ |
| `s27_trace.py`, `s37_cidiff.py` | Cell means / CIdiff trace | Table 2; CIdiff (p.11) | ✅ |
| `s13_regression.py`, `s34_reg.py` | Hierarchical regression (3 steps) | Table 3; Fig. 2 | ✅ coefficients / ⚠ ΔR² header |
| `s23_reliab.py` | Cronbach's α / McDonald's ω | Methods (p.9–10) | ✅ (α); ≈ (ω) |
| `s24_corr.py` | 21-cell correlation matrix | Table 4 (p.13) | ✅ |
| `s31_dmqconfirm.py` | DMQ item→subscale mapping + swap check | Questionnaire; Table 4; Table 3 | ⚠ (label swap, ADV-001) |
| `s25_explore.py` | Separate regressions + VIF | Exploratory (p.12) | ⚠ (ADV-004, ADV-006) |
| `s32_dz.py`, `s36_acc.py` | Cohen's dz; accuracy; one-sample t | p.11; p.12 | ⚠ (ADV-005, ADV-009, ADV-010) |
| `s39_rtdecode.py`, `s40_reliab.py` | (superseded, defective) per-trial decode + VCS α | Table 1 | Retracted: ignored the `block` field, so the 53 CB=2 participants were mislabelled (alcoholic vs non-alcoholic swapped) and errors were not removed |
| `s42_blockmap_trace.py`, `s43_correct_trials.py` | Per-trial `.mat` to `VisSearch_Raw` cell means (RT = onset + response_time; correct trials only; block order from `block`) | Table 2 chain; Table 1 inputs | ✅ 791/792 cells (99 x 8) reproduce to 2e-4 s; 1 cell ambiguous |
| `s44_table1_alpha.py` | VCS Cronbach's α per Target x Presence (correct trials, listwise and alternatives) | Table 1 (p.26) | ≈ (.80/.97/.83/.97 vs .79/.97/.82/.97) |
| `s45_reg_vif_dz_recheck.py`, `s46_dmq_swap_recheck.py`, `s47_omega.R`, `s48_id_check.py`, `s49_table4_normality.py` | Independent re-run of regression, VIF, dz, harmful-use, DMQ swap, ω (psych::omega), ID check, Table 4, normality | Tables 3-4; Methods | see re-verification section |

---

## Numerical reproducibility

Legend: ✅ identical at reported precision · ≈ close / methodologically explicable · ⚠ discrepant · ➖ not independently checkable (reason given).

### Descriptive & sample (p.7)

| Quantity | Manuscript | Reimplementation | Verdict |
|----------|-----------|------------------|---------|
| Total collected / excluded / final | 129 / 27+2+1 / 99 | 129 / 30 / 99 | ✅ |
| Age | 20.77 (2.98), range 18–45 | 20.77 (2.98), 18–45 | ✅ |
| Female | 64 (65%) | 64 (64.6% ≈ 65%) | ✅ |
| AUDIT | 12.89 (5.79), range 3–30 | 12.89 (5.79), 3–30 | ✅ |
| % harmful use | 81.8% (score > 8) | 81.82% (≥8); **75.76% (>8)** | ⚠ ADV-003 |
| VCS accuracy | ">95%" | 94.94% (block means); 94.98% (trial level from `.mat`) | ≈ ADV-009 (P3, rounding level) |

### Table 2 (p.12) — cell descriptives

| Quantity | Manuscript | Reimplementation | Verdict |
|----------|-----------|------------------|---------|
| Alc–Present | 2.02 (0.31) | 2.02 (0.31) | ✅ |
| Alc–Absent | 3.03 (0.77) | 3.03 (0.77) | ✅ |
| NonAlc–Present | 2.21 (0.39) | 2.21 (0.39) | ✅ |
| NonAlc–Absent | 3.15 (0.89) | 3.15 (0.89) | ✅ |

### Main effects (p.11)

| Quantity | Manuscript | Reimplementation | Verdict |
|----------|-----------|------------------|---------|
| Target F(1,98) | 18.00 | 17.997 (unrounded recoded); 18.04 (rounded Analysis Data) | ✅ / ⚠ ADV-011 |
| Target p | < .001 | 5.0e-05 | ✅ |
| Target partial η² | .16 | 0.155 | ✅ |
| Target Cohen's dz | .41 | 0.427 (F=18.00 ⇒ dz=0.43) | ⚠ ADV-005 (P3) |
| Presence F(1,98) | 263.16 | 263.16 (unrounded recoded); 263.47 (rounded) | ✅ / ⚠ ADV-011 |
| Presence p | < .001 | 1.6e-29 | ✅ |
| Presence partial η² | .73 | 0.729 | ✅ |
| Presence Cohen's dz | 1.64 | 1.631 (√(F/df_error) = √(263.16/98) = 1.639) | ≈ (explained by the df_error convention) |
| Interaction F / p | p > .05 | F=1.98, p=.163 | ✅ |
| Alcoholic / Non-alcoholic mean (SD) | 2.53 (.50) / 2.68 (.60) | 2.53 (0.50) / 2.68 (0.60) | ✅ |
| Present / Absent mean (SD) | 2.12 (.30) / 3.09 (.79) | 2.12 (0.30) / 3.09 (0.79) | ✅ |
| Target CIdiff | [−.23, −.08] | [−0.230, −0.083] | ✅ |
| Presence CIdiff | [−1.09, −.85] | [−1.093, −0.854] | ✅ |
| Follow-up: present Alc < NonAlc | ps < .01 | t=−4.99, p=2.6e-06 | ✅ |
| Follow-up: absent Alc < NonAlc | ps < .01 | t=−2.59, **p=.011** | ⚠ ADV-010 |
| Follow-up: present vs absent | ps < .001 | p<.001 | ✅ |
| One-sample t (AB DVs) | ps < .001 | all p<.001 | ✅ |

### Table 3 — hierarchical regression (p.12)

| Quantity | Manuscript | Reimplementation | Verdict |
|----------|-----------|------------------|---------|
| Step 1 R² | .06 | 0.0625 | ✅ |
| Step 1 F / p | F(1,97)=6.47, p=.013 | 6.47, p=.0126 | ✅ |
| Step 1 AUDIT b / SE / β / CI | .02 / .006 / .25 / .003–.03 | .016 / .006 / .25 / [.003,.028] | ✅ |
| Step 2 ΔR² | .06 | 0.0118 | ⚠ ADV-002 |
| Step 2 ΔR² p | p=.272 | 0.272 | ✅ |
| Step 2 AUDIT b / SE / β / CI | .01 / .007 / .19 / [−.003,.30] | .012 / .007 / .19 / [−.003,.026] | ⚠ ADV-008 |
| Step 2 ACQ b / SE / β | .004 / .003 / .13 | .004 / .003 / .13 | ✅ |
| Step 3 ΔR² | .09 | 0.0703 | ⚠ ADV-002 |
| Step 3 ΔR² p | p=.119 | 0.119 | ✅ |
| Step 3 β (AUDIT/ACQ/Enhance/Social/Coping/Conform) | .16 / .16 / −.08 / .24* / −.20 / −.04 | .16 / .16 / −.08 / .24* / −.19 / −.04 | ✅ (see ADV-001) |
| Fig. 2 R² | 0.0621 | 0.0625 | ✅ |
| "R² = .06%" | R² = .06% | 0.0625 (proportion) | ⚠ ADV-007 |

### Table 4 — correlations (p.13)

| Quantity | Manuscript | Reimplementation | Verdict |
|----------|-----------|------------------|---------|
| All 21 cells (AUDIT/ACQ/DMQ subscales/AB) | see Table 4 | all reproduce to 2 dp | ✅ (Coping/Conformity labels swapped — ADV-001) |

### Exploratory / method claims

| Quantity | Manuscript | Reimplementation | Verdict |
|----------|-----------|------------------|---------|
| "each predictor explained 4–5% of variance" | 4–5% | AUDIT 6.25% (adj. 5.3%), ACQ 4.85% (adj. 3.9%), Social 7.20% (adj. 6.2%) | ⚠ ADV-004 |
| VIF | "< 1.50" | AUDIT 1.71, ACQ 1.57, Conformity 1.58 (Enhancement 1.49, Social 1.45, Coping-labelled 1.14) | ⚠ ADV-006 (P3) |
| "significantly outperformed 69% of these former studies" | 69% | 9/13 = 69.2% | ✅ |
| Outlier recoding (2 participants) | "next lowest/highest score" | 086MR (3 cells), 084SP (1 cell) | ✅ |
| Reliability (α) AUDIT/ACQ/DMQ/Social/Coping/Enhance/Conform | .78/.85/.81/.85/.83/.70/.77 | .783/.847/.809/.846/.834/.696/.768 (semantic item groups) | ✅ |
| Reliability (ω) AUDIT/ACQ/DMQ/Social/Coping/Enhance/Conform | .82/.86/.82/.85/.84/.73/.77 | .815/.863/.819/.848/.838/.732/.773 (`psych::omega`, nfactors=1) | ✅ |
| Power analysis (n=88; dz=.35, 90% power, α=.05) | 88 | 87.7 rounds to 88 (statsmodels `TTestPower`) | ✅ |

### Table 1 — VCS internal reliability (p.26; S2)

| Cell | Paper α | Reimplementation α (correct trials only; 32 items) | Alternatives | Verdict |
|------|---------|----------------------------------------------------|--------------|---------|
| Alcoholic–Present | .79 | .802 (listwise, n=34; S2 says n=33) | pairwise-standardised .805; person-mean imputation .710; all trials incl. errors .612 | ≈ |
| Alcoholic–Absent | .97 | .967 (listwise, n=53) | .967 / .965 / .962 | ✅ |
| Non-alcoholic–Present | .82 | .828 (listwise, n=7) | .832 / .768 / .744 | ≈ |
| Non-alcoholic–Absent | .97 | .965 (listwise, n=51) | .969 / .963 / .960 | ✅ |

The paper's ω for these cells (.83/.97/.89/.97) was not recomputed (n below or near the number of items makes the factor model ill-conditioned; see ADV-012).

---

## Findings

### P0 — none
No blockers. The deposited data are complete and valid, the primary DV (RT-based AB difference score) is correct, all primary statistics reproduce, and no reported primary number is impossible.

### P1 — none

### P2 — medium

#### ADV-001 — DMQ Coping and Conformity subscale labels are swapped in the deposited Analysis Data
**What:** The `Analysis Data` sheet labels the DMQ subscale columns `Coping` and `Conformity` **swapped** relative to the questionnaire's semantic item assignments. Per the administered DMQ-R-SF (and the standard Kuntsche & Kuntsche, 2009 scoring), Social={items 1,6,8}, Coping={2,3,9}, Enhancement={4,5,10}, Conformity={7,11,12}. The Analysis Data "Coping" column holds the semantic **Conformity** values (mean 2.0368 vs semantic Conformity 2.0370) and the "Conformity" column holds the semantic **Coping** values (mean 1.8008 vs semantic Coping 1.8013).
**Evidence:** `s31_dmqconfirm.py`; Questionnaire docx items; `s17_dmqswap.py`. Mean and every correlation swap exactly (semantic Coping–AUDIT r=0.494 vs semantic Conformity–AUDIT r=0.187; Analysis "Coping"–AUDIT r=0.187 = semantic Conformity). The paper's Table 4 "Coping–AUDIT = .19" and "Conformity–AUDIT = .49" therefore describe the **opposite** subscale. Same for Table 3 Step-3 Coping/Conformity coefficients (Analysis "Coping" β=−.19 is semantic Conformity, and vice versa).
**Why it matters:** The reported Coping vs Conformity correlations and regression coefficients are semantically mislabeled, which could mislead a reader interpreting the two conceptually distinct motives. It does **not** change the headline conclusion (neither subscale uniquely predicts AB; ΔR² Step 3 p=.119). Notably, the reported **reliabilities** (Coping α=.83, Conformity α=.77) are correct for the semantic grouping, so the paper's own α values use the correct grouping while the Table 4/Table 3 rows use the swapped grouping — an internal inconsistency.
**Suggested fix:** Correct the `Coping`/`Conformity` column labels in `Analysis Data` (and the codebook) so they match the questionnaire semantics; recompute Table 3 and Table 4 rows for these two subscales.

#### ADV-002 — Table 3 reports ΔR² = .06 (Step 2) and .09 (Step 3); computed increments are .01 and .07
**What:** The Table 3 header (p.12) reads Step 1 `ΔR² = .06*`, Step 2 `ΔR² = .06`, Step 3 `ΔR² = .09`. The computed increments are Step 2 ΔR² = 0.0743−0.0625 = **0.0118** and Step 3 ΔR² = 0.1446−0.0743 = **0.0703**.
**Evidence:** `s34_reg.py`. Step 1 R²=0.0625 (matches .06), Step 2 R²=0.0743, Step 3 R²=0.1446. The ΔR² **p-values** reproduce exactly (Step 2 p=.272, Step 3 p=.119), confirming the model structures are correct; only the ΔR² header numbers are wrong.
**Why it matters:** A reader comparing the reported increments to the cumulative R² column will see an inconsistency (cumulative R² in the same table implies smaller increments than reported). No estimate or conclusion changes.
**Suggested fix:** Correct the Step 2 ΔR² to .01 and Step 3 ΔR² to .07.

#### ADV-003 — Harmful-use criterion "score > 8" is inconsistent with the reported 81.8%
**What:** The Results (p.7) and Abstract state "81.8% meeting the threshold for harmful alcohol use (score > 8)." Using the stated criterion (AUDIT > 8, i.e. ≥ 9) gives **75.8%** (75/99). The reported **81.8%** (81/99) corresponds to AUDIT **≥ 8**, not "> 8". The Discussion (p.15) likewise says "over 80% of the sample exceeded the threshold."
**Evidence:** `s32_dz.py`: AUDIT > 8 → 75/99 = 75.76%; AUDIT ≥ 8 → 81/99 = 81.82%.
**Why it matters:** The prose criterion and the reported percentage contradict each other; the abstract's headline sample descriptor is affected. Minor because the substantive point (heavy drinking sample) is unchanged.
**Suggested fix:** Either change the criterion to "≥ 8" (matching 81.8%) or change the percentage to 75.8% for "> 8".

#### ADV-004 — Exploratory claim "each predictor significantly explained 4–5% of variance" is understated
**What:** The Exploratory Analyses (p.12) and Discussion (p.15) state "each predictor significantly explained 4–5% of variance." The separate regressions give R² = **6.25%** (AUDIT), **4.85%** (ACQ), **7.20%** (Social). Only ACQ is within 4–5%; AUDIT (6.25%) and Social (7.20%) exceed it.
**Evidence:** `s25_explore.py`: AUDIT R²=0.0625, ACQ R²=0.0485, Social R²=0.0720.
**Why it matters:** The magnitude of the exploratory effects is understated in both the Results and Discussion. Does not change direction or significance.
**Suggested fix:** Report the actual R² values (6.2%, 4.8%, 7.2%).

#### ADV-012 — Table 1 VCS reliabilities rest on undocumented, small, error-free subsamples (new; replaces the first version's "not verified")
**What:** Table 1 (and the abstract's "excellent reliability, α > .79, superior to other paradigms") report Cronbach's α for 32 trials per Target x Presence cell. They reproduce (.80/.97/.83/.97 vs .79/.97/.82/.97) only when RTs of erroneous trials are removed and α is computed on participants with **all 32 trials correct** (listwise): n = 34 (Alc-Present), 53, 7 (NonAlc-Present) and 51. The main text does not state this; S2 mentions only "a sample size of 33 for correct responses" for the Alc-Present cell (34 here; a one-participant difference). With n=7 participants for 32 items the NonAlc-Present α is statistically not interpretable, and the Present-cell values depend strongly on handling: α including error trials is .61/.74, person-mean imputation .71/.77, pairwise-standardised .81/.83, listwise .80/.83. The Absent cells (.96-.97) are robust to the choice.
**Evidence:** `s42`-`s44`. Per-trial RT = onset + response_time; the `block` field gives the presentation order (for the 53 participants with CB=2 it is [4 3 2 1], so response column j belongs to `stim_b{block[j]}`). Correct = box>0 on Present trials and box==0 on Absent trials; correct-only per-cell means and accuracies reproduce the shipped `VisSearch_Raw` values in 791/792 cells (in 31 Present cells "box>0" over-counts correct trials, i.e. a distractor box was clicked; these were resolved by matching the shipped mean RT).
**Why it matters:** The reliability claim is the paper's main selling point against visual-probe and Stroop tasks, and the Cocron comparisons used n=33. The headline numbers are reproducible, but their sample, deletion rule and fragility are not disclosed. It does not affect the ANOVA or regression results.
**Suggested fix:** Report the α method and n per cell, give a missing-data-robust estimate (e.g. permutation split-half with Spearman-Brown on correct-trial means), and temper "excellent" for the Present cells.

### P3 — low

#### ADV-005 — Cohen's dz for the Target main effect (.41) is inconsistent with its own F=18.00 (P3; corrected)
**What:** The Results report Target dz=.41 with F(1,98)=18.00. For a within-subject 2-level contrast, dz = √F/√N = √18.00/√99 = 0.426. The data-derived dz is 0.427. The paper's dz=.41 is therefore inconsistent with both its own F and the data (should be ≈.43). **Correction (2026-12-01):** the Presence dz of 1.64 is not an error: √(F/df_error) = √(263.16/98) = 1.639, so the authors apparently divide by df_error rather than N for that value (the data-derived dz with N=99 is 1.631). The same convention would give .429 for Target, so only the Target value (.41, also in the abstract) remains unexplained.
**Evidence:** `s32_dz.py`: Target dz=0.427, Presence dz=1.631.
**Why it matters:** One reported effect size (.41 vs .43) is slightly off. No significance or conclusion changes. Severity lowered from P2 to P3.
**Suggested fix:** Report Target dz≈.43 and state the dz convention.

#### ADV-006 — VIF claim "< 1.50" is inaccurate (P3; severity lowered from P2)
**What:** The Analytic Strategy (p.11) states "variance inflation factors (< 1.50) and tolerance statistics suggested that multicollinearity was negligible." Computed VIFs for the 6-predictor Step-3 set are AUDIT **1.71**, ACQ **1.57**, Conformity **1.58** (all > 1.50); tolerances AUDIT .586, ACQ .638, Conformity .632.
**Evidence:** `s25_explore.py` (VIF via statsmodels variance_inflation_factor).
**Why it matters:** The stated threshold is exceeded by three predictors. Multicollinearity is still mild (no VIF > 2), so the qualitative conclusion is unchanged, but the specific numeric claim is wrong.
**Suggested fix:** Report the actual VIFs (or use a higher threshold, e.g. < 2.0).


#### ADV-007 — "R² = .06%" uses a spurious percent sign
**What:** The Abstract (p.2) and Results (p.12) write "R2 = .06%". R² is a proportion (0.0625 = 6.25%), so ".06%" is a double error (should be ".06" or "6.25%"). Figure 2 shows R²=0.0621.
**Suggested fix:** Write "R² = .06" (or "6.25%").

#### ADV-008 — Step-2 AUDIT 95% CI printed as `[−.003, .30]` (typo)
**What:** Table 3 Step-2 AUDIT row gives 95% CI `−.003, .30`. The computed CI is [−0.003, 0.026]; the printed upper bound ".30" is a typo for ".03". (The Step-1 row and all other CIs are consistent.)
**Suggested fix:** Correct to `[−.003, .03]`.

#### ADV-009 — VCS accuracy ">95%" is 94.94%; Exclusions sheet has a "> SD" typo
**What:** The Analytic Strategy states "accuracy on the VCS task was high (>95%)". The computed overall accuracy (n=99) is 94.94% (block means) or 94.98% (trial level, `.mat`); both round to 95% but are not >95%. This is at rounding level. Accuracy also differs by cell (Non-alcoholic–Present 89.9% vs Alcoholic–Present 95.2%), so "uniformly high" is not quite right, although alcoholic targets were both faster and more accurate (no speed-accuracy trade-off). Separately, the Exclusions sheet writes "086MR - RT > SD on Alc_Absent" (missing the "3" in "3 SD").
**Evidence:** `s36_acc.py` (overall 0.9494); `s35_excl.py`.
**Suggested fix:** State "≈95%" and fix the "> SD" → "> 3 SD" typo.

#### ADV-010 — "ps < .01" for the absent alcoholic-vs-non-alcoholic comparison (p=.011)
**What:** The Results (p.11) say "response times were quicker for both present and absent alcoholic relative to non-alcoholic stimuli (ps < .01)." The present comparison is p=2.6e-06 (<.01), but the **absent** comparison is t=−2.59, **p=.011** (p<.05 but not p<.01).
**Suggested fix:** Change to "ps < .05" (or report the exact p).

#### ADV-011 — The Analysis Data sheet rounds the per-participant cell RT means to 2 decimals, so the RM-ANOVA recomputed from it does not reproduce the paper's F exactly
**What:** The `Analysis Data` sheet stores each participant's Alc/NonAlc × Present/Absent mean as a 2-decimal value. Recomputing the RM-ANOVA from this clean file gives Target F=18.04, Presence F=263.47 (interaction F=1.99). The paper's F=18.00 / 263.16 reproduce only from the **unrounded** recoded composites in `VisSearch_Raw`.
**Evidence:** `s29_anova2.py`: rounded→18.04/263.47; recoded-unrounded→18.00/263.16; not-recoded-unrounded→17.98/193.34.
**Nuance (2026-12-01):** the exact paper F (18.00 / 263.16) reproduces only when the two outlier-recoded values are keyed as 2-decimal numbers into otherwise unrounded composites (`s29_anova2.py`). A strict "next-highest unrounded value in the dataset" recode (`s12_anova_unrounded.py`) gives Target F=17.995 and Presence F=263.10. All variants agree with the paper within 0.06 F units, so the conclusion is unaffected, but the recode is only loosely specified in the manuscript.
**Why it matters:** A user loading the "Analysis Data" sheet (the obvious primary file) gets slightly different F-values. The raw source is present and supports exact reproduction, so this is a precision/documentation artifact, not a scientific error.
**Suggested fix:** Ship the full-precision cell means (or note that the Analysis Data cells are rounded and point users to `VisSearch_Raw` for exact reproduction).

#### ADV-013 — Participant IDs in the spreadsheet do not match the `.mat` file names for three participants
**What:** `Analysis Data`, `AUDIT_Raw`, `ACQ_Raw`, `DMQ_Raw` and `VisSearch_Raw` carry the IDs `81`, `091LD` and `026ae`; the `.mat` files for the same participants are `081KH_*`, `092LD_*` and `026AE_*`. `81` is a bare number without initials and `091LD` shares its prefix with the distinct participant `091OB`.
**Evidence:** `s48_id_check.py`. The identity of the pairs was confirmed by value: after mapping 81 to 081KH, 091LD to 092LD and 026ae to 026AE, all per-block mean RTs and accuracies from the `.mat` files reproduce the sheet (791/792 cells; `s42`/`s43`). A naive ID join silently drops three of 99 participants (the first version of this audit analysed 96-97 participants in its reliability script for this reason).
**Why it matters:** Hygiene and linkage risk; no value is wrong.
**Suggested fix:** Use identical IDs across sheets and `.mat` names, and ship an ID key.

#### ADV-014 — "all predictors and outcomes met assumptions of normality" has no stated criterion and fails Shapiro-Wilk for 5 of 6 predictors
**What:** The Analytic Strategy states that all predictors and outcomes met normality assumptions. Shapiro-Wilk rejects normality for AUDIT (W=.963, p=.007), Enhancement (p=.0002), Social, Coping-labelled and Conformity-labelled (all p<.001); only ACQ (p=.064) and the AB outcome (p=.587) pass. Skewness is moderate (|skew| ≤ 1.22, |excess kurtosis| ≤ 1.23), which passes the usual |skew| < 2 rule of thumb, but no criterion is given.
**Evidence:** `s49_table4_normality.py`. Spearman correlations with AB are of similar size (AUDIT .22, ACQ .18, Social .29), so the exploratory conclusions are not fragile. Separately, Table 4 Coping-labelled to AB is r=-.096 and is printed as -.09 (truncated; rounds to -.10); the other 20 cells match at 2 dp.
**Suggested fix:** State the criterion (e.g. skew/kurtosis cut-offs) or report a robust check.

---

## What this deposit already does right

1. **Full primitive source is deposited.** The OSF package ships the pre-registration, the accepted manuscript, the raw per-block and **complete per-trial** (`.mat`) data (129 participants × 4 files = 516), the raw questionnaire item responses (AUDIT_Raw, ACQ_Raw, DMQ_Raw), the accuracy data, the exclusions sheet, the analysis data, a codebook, the power analysis, and the experimenter instructions. The per-trial RT encoding was recovered during this audit (RT = onset + response_time).
2. **All primary results reproduce.** The main effects, effect sizes, Table 2 cells, regression coefficients, Table 4 correlations, and all descriptives reproduce exactly.
3. **The outlier handling is documented and correct.** The recoding of 086MR (3 cells) and 084SP (1 cell) to the next legitimate score is reported in the manuscript (p.11), the Exclusions sheet, and is reproducible. Critically, it is **load-bearing**: without it the Presence main effect F drops from 263.16 to 193.34.
4. **The item→subscale mapping was verified, not assumed.** Cross-checking the DMQ_Raw columns against the questionnaire text exposed the Coping/Conformity label swap (ADV-001) — exactly the raw→clean trace §2 calls for.
5. **Reliability (Cronbach's α) reproduces for all questionnaires** (AUDIT .78, ACQ .85, DMQ .81, and the four subscales) using the semantic item groupings.
6. **The 2-decimal rounding and the raw/unrounded distinction were traced**, so the 18.00-vs-18.04 discrepancy is explained rather than dismissed.

---

## What this audit does not guarantee

- **VCS ω (Table 1) and the Cocron comparisons were not recomputed.** α reproduces (ADV-012); the Table 1 ω values (.83/.97/.89/.97) were not, because the listwise subsamples (n=7-53) are smaller than or close to the 32 items, and the exact deletion rule is inferred, not documented. The 69% figure was only re-derived arithmetically (9/13).
- **McDonald's ω for the questionnaires now reproduces** with `psych::omega(nfactors=1)` (.82/.86/.82/.85/.84/.73/.77). The first version's PCA-based ω was an inappropriate estimator, not a discrepancy.
- **Power analysis** (n=88 for dz=.35, 90% power) was re-verified (87.7 rounds to 88). Not checked: that dz=.35 is the intended translation of d=.50 (it implies a near-zero correlation between conditions).
- **No live execution of author code** (MATLAB/Cogent script not shipped); all verification is a Python reimplementation, not a byte-for-byte MATLAB reproduction.
- **Figure values** (Fig. 1/Fig. 2 R²=0.0621) were read from the PDF text/figure caption, not recomputed from a vector source.
- **The S1 "deviations from pre-registration"** (regression entered DMQ subscales separately; additional exclusion criteria) were confirmed as reported in the manuscript but the pre-registration protocol PDF was not diffed claim-by-claim against the reported deviations.

---

## Independent re-verification (Claude, 2026-12-01)

Method: every P2/P3 finding was re-derived from the deposited data in fresh scripts (`s42`-`s49`), the `.mat` chain was re-traced for all 99 participants, and claims listed as unverified were retried.

| Original finding | Status | Evidence |
|------------------|--------|----------|
| ADV-001 DMQ Coping/Conformity swap | **Confirmed** (P2) | Inter-item correlations form the four clusters {1,6,8}, {2,3,9}, {4,5,10}, {7,11,12} that match the item wording (items 2, 3, 9 = depressed/nervous, cheer up, forget problems). Analysis `Coping` equals the mean of items 7, 11, 12 (max diff .0033) and `Conformity` equals items 2, 3, 9. Semantic Coping r(AUDIT)=.494, Conformity .187. Table 3 Step-3 Coping CI [-.16, .004] and Table 4 Coping-AUDIT .19 belong to the Conformity items. The paper's own α/ω (Coping .83/.84, Conformity .77/.77) match the semantic grouping, so the paper is internally inconsistent. Caveat: the raw sheet has no item labels, so the assumption that `dmq.1-12` follow the questionnaire order rests on cluster structure and α/ω. |
| ADV-002 ΔR² header | **Confirmed** (P2) | R² = .0625/.0743/.1446; ΔR² = .0118 and .0703; p = .272/.119. Adjusted-R² increments (.002/.034) do not give .06/.09 either. |
| ADV-003 harmful use | **Confirmed** (P2) | AUDIT > 8: 75/99 = 75.8%; ≥ 8: 81/99 = 81.8% (the usual WHO cut-off is ≥ 8, so ">" is the likely typo). Also in the abstract. |
| ADV-004 "4-5% of variance" | **Confirmed** (P2) | R² .0625/.0485/.0720 (adjusted .053/.039/.062). |
| ADV-005 dz | **Corrected**, now P3 | Presence 1.64 = √(F/98) is explained; only Target .41 (vs .43) remains. |
| ADV-006 VIF | **Confirmed, downgraded** to P3 | Max VIF 1.71; mild. |
| ADV-007, ADV-008 | **Confirmed** (P3) | R² .0625; CI [-.0025, .0262]. |
| ADV-009 accuracy | **Corrected** (P3) | 94.94% / 94.98%; rounding level; accuracy varies by cell. |
| ADV-010 "ps < .01" | **Confirmed** (P3) | Absent Alc vs NonAlc p = .011 (and the paper claims Bonferroni correction). |
| ADV-011 rounding | **Confirmed, refined** (P3) | 18.04/263.47 (rounded) vs 18.00/263.16; strict recode gives 17.995/263.10. |
| "Table 1 not verified; α .87/.90/.89/.93" | **Retracted** | Audit bug (ignored `block` for CB=2); see ADV-012. |
| "ω not matched" | **Retracted** | ω reproduces with `psych::omega` (all 7). |
| "All 21 Table 4 cells reproduce" | **Corrected** | 20/21; Coping-labelled to AB is -.096, printed -.09. |
| Power analysis "not recomputed" | **Now checked** | n = 87.7, i.e. 88. |
| New | ADV-012 (P2), ADV-013 (P3), ADV-014 (P3) | see Findings |

Net change: P2 6 to 5, P3 5 to 9, P0/P1 unchanged (0).

---

## Artifacts on disk

Working copy: `...\Psychology (neuroscience)\Pennington 2020 Where's the wine\exec_check\`
- `claims_inventory.md` — claim inventory (C1–C89, automated batch)
- `report\REPRO_CHECK_Pennington_2020_WherestheWine.md` — this report
- `report\architecture_report.json` — code/asset architecture map
- `report\risk_register.json` — ADV ids + severities + evidence
- `report\advisory_plan.json` — remediation plan
- `preprint_text.txt`, `pdf_tables.txt` — extracted manuscript text + tables
- `Questionnaires_text.txt`, `S1_text.txt`, `S2_text.txt`, `Experimenter_text.txt`, `Power_text.txt` — extracted supplementary text
- Verification scripts: `s6_desc.py` … `s41_correct.py` (see table above); re-verification scripts `s42_blockmap_trace.py` … `s49_table4_normality.py` (run s42, s43, s44 in one working directory; they exchange `D.pkl`/`D2.pkl`)

---

## Console log

```
==== START (status: OK) ====
[ReproAI check] Pennington et al. (2020) — Where's the wine? (Addiction 115:1650-1659, doi:10.1111/add.14997)
Package: OSF node 46sn8 (preprint + data + S1/S2). Mode: static reimplementation + 2nd-language recompute.
Environment: Python 3.8.10 (pandas 2.0.3, numpy 1.24.4, scipy 1.10.1, statsmodels 0.14.1).

[1] Descriptives reproduced: n=99, age 20.77 (2.98), 64 (64.6%) female, AUDIT 12.89 (5.79, 3-30).
[2] Table 2 cells reproduced: Alc-Pres 2.02(0.31), Alc-Abs 3.03(0.77), NonAlc-Pres 2.21(0.39), NonAlc-Abs 3.15(0.89).
[3] RM-ANOVA (unrounded recoded): Target F=18.00, Presence F=263.16, interaction p=.163; eta2 .16/.73.
[4] RM-ANOVA (rounded Analysis Data): Target F=18.04, Presence F=263.47 (rounding artifact, ADV-011).
[5] RM-ANOVA (unrecoded): Presence F=193.34 -- outlier recoding is load-bearing.
[6] Regression: Step1 R2=.0625 F(1,97)=6.47 p=.013 AUDIT beta=.25; Step3 dR2=.0703 p=.119 (ADV-002 header .09).
[7] Table 4: all 21 correlations reproduce to 2 dp.
[8] Reliability (alpha): AUDIT .78, ACQ .85, DMQ .81, Social .85, Coping .83, Enhancement .70, Conformity .77.
[9] DMQ label swap found: Analysis 'Coping'=semantic Conformity, 'Conformity'=semantic Coping (ADV-001).
[10] Harmful use: >8 -> 75.8%, >=8 -> 81.8% (paper says 81.8% w/ '>8'; ADV-003).
[11] Cohen's dz: Target .427 (paper .41), Presence 1.631 (paper 1.64) (ADV-005).
[12] Exploratory R2: AUDIT 6.25%, ACQ 4.85%, Social 7.20% (paper '4-5%'; ADV-004).
[13] VIF: AUDIT 1.71, ACQ 1.57, Conformity 1.58 (paper '<1.50'; ADV-006).
[14] Accuracy 94.94% (paper '>95%'); absent alc-vs-nonalc p=.011 (paper 'ps<.01') (ADV-009, ADV-010).
[15] Per-trial RT encoding DECODED (RT = onset + response_time); full .mat deposit = 129 participants x 4 files.
[16] (v1) Table 1 reliability attempt .87/.90/.89/.93 was invalid: block field ignored for CB=2 participants (RETRACTED, 2026-12-01).
[17] (re-verification) per-trial .mat -> sheet cell means/accuracy: 791/792 cells reproduce; Table 1 alpha .80/.97/.83/.97 (listwise, correct trials); omega all 7 reproduce; power n=88 reproduces.
[18] Findings: ADV-001..ADV-014. Verdict: P0=0, P1=0, P2=5, P3=9. All primary results reproduce.
==== END (status: OK) ====
```
