# ReproAI Reproducibility Report — Schenk, Müller & Keiser (2024)

**Engine:** ReproAI audit discipline (REPRO_STANDARDS.md v1)
**Rules:** §1 claim inventory (approved), §2 primitive-source trace, §3 conventions, §4 no silent "cannot verify", §5 second-language recompute, §6 live execution, §7 prose/figures/consistency, §8 self-audit, §9 P0–P3 rubric, §10 house output.
**Audit date:** 2026-11-23 (independent re-verification and corrections 2026-12-01, see the section before the console log)
**Package:** *Social Status and the Moral Acceptance of Artificial Intelligence* — Zenodo record 13850549 (concept DOI 10.5281/zenodo.13850548). Downloaded package size 501,944 bytes; MD5 `94A3888A9623ABB08A4D728A110289FD`.
**Mode:** Live execution (author's R code re-run end-to-end on a clean session) + independent Python recompute.
**Host environment:** Windows; R 4.6.1 (2026-06-24, ucrt) with mice 3.19.0, lme4 2.0.6, lmerTest 3.2.1, broom.mixed 0.2.9.7, parameters 0.29.2, car 3.1.5, here 1.0.2, dplyr 1.2.1, tidyr 1.3.2, ggplot2 4.0.3. Python 3.8.10 with statsmodels 0.14.1, pandas 2.0.3, numpy 1.24.4, scipy 1.10.1.
**Paper:** Schenk, Müller & Keiser, *Sociological Science* 11:989–1016, doi:10.15195/v11.a36 (journal pages 989–1016; PDF 28 pages). Computed in R 4.3.0 (paper, p.1002).

---

## Bottom line

| Severity | Count | IDs |
|----------|-------|-----|
| P0 blocker | 0 | — |
| P1 high | 0 | — |
| P2 medium | 3 | ADV-001, ADV-002, ADV-007 |
| P3 low | 6 | ADV-003, ADV-004, ADV-005, ADV-006, ADV-008, ADV-009 |

**Verdict.** This is an unusually strong reproduction package. The author's R script runs end-to-end on a clean session and regenerates **both** result CSVs **byte-for-byte** (462/462 and 72/72 cells identical to the shipped files; the CSVs hold values rounded to two decimals, so byte identity holds at that precision), and the regenerated imputed dataset (`..._MI.rds`) is value-identical to the shipped one. Every coefficient and SE of Table 3 (all 5 columns) matches the shipped CSV, the pooled AICs reproduce (M1 13131.12 vs 13,131; M5 13136.12 vs 13,136), the ICCs reproduce from the crossed null model (respondent 0.0799 vs 0.08; deck 0.0059 vs 0.006), the first post-hoc F-test reproduces (F=326.6653 vs 326.67), and an independent Python/statsmodels recompute matches the headline M1 coefficients. **No P0 or P1 findings.** One reported test statistic does **not** match the model it is described under: the post-hoc test "male gender framing = functional framing" (F=0.4674) is the AI-only M2 result, whereas M1, the model the surrounding text discusses, gives F=0.0474 (ADV-007, P2; the "insignificant" conclusion is unchanged). Other findings: one prose typo (ADV-001), one table-header error (the 5th column of Table 3 is labeled "M6: All" but is the M5 interaction model, ADV-002), and hygiene items (equivalence-income label, respondent-level covariates imputed row by row, loose "exactly 3.5" wording, R version drift, an unavailable archived dependency `carEx`, a figure-render difference). None of these changes the direction or significance of any substantive conclusion.

---

## Independent reimplementation table

| Script | Re-implements | Manuscript exhibit / claim | Status |
|--------|---------------|----------------------------|--------|
| `verify_table2.R` | Table 2 respondent-level descriptives | Table 2 (p.1001) | ✅ reproduced |
| `icc_check.R` | Crossed null multilevel model → ICCs | Prose (p.1001): ICC 0.08 / 0.006 | ✅ reproduced |
| `compare_paper_shipped.py` | Paper Table 3 values vs shipped `allmodels_tab1.csv` | Table 3 (p.1002), all 5 columns | ✅ 90/90 match |
| `py_crosscheck.py` / `py_coefs.py` | statsmodels MixedLM (complete-case, REML) | Table 3 M1 coefficients | ✅ 8/9 match (intercept degenerate in statsmodels) |
| `check_design.R` / `design_check2.py` | 3³×2⁴ universe, exclusion, 132-vignette sample | Design section (p.999–1000) | ✅ reproduced |
| `na_check.py` | Missing-value counts | Prose (p.1001): 10 imputations for income | ✅ reproduced |
| `deck_check.py` | Deck distribution, "23–28/deck", 22 decks | Prose (p.1000) | ✅ reproduced |
| `explore_socsci.R` | Data structure (3468 rows, entity counts) | Table 3 "Number of vignettes" | ✅ reproduced |

---

## Numerical reproducibility

Legend: ✅ identical at reported precision · ≈ close / methodologically explicable · ⚠ discrepant · ➖ not independently checkable (reason given).

### Table 2 (p.1001) — Sample description

| Quantity | Manuscript | Reimplementation | Verdict |
|----------|-----------|------------------|---------|
| Gender: female / male / other | 285 / 289 / 4 (49 / 50 / 1%) | 285 / 289 / 4 (49.3 / 50.0 / 0.7%) | ✅ |
| Years of schooling (mean) | 16 | 16.23 | ✅ |
| Age (mean) | 32 | 32.02 | ✅ |
| Household income in dollars (PPP), mean | 2190 | 2190.67 (equivalence-adjusted `income_ppp/sqrt(hh_groesse)`, 522 respondents with income) | ≈ (label only, see ADV-003) |
| Region: Germany / Switzerland-Austria / Other | 426 / 70 / 82 (74 / 12 / 14%) | 426 / 70 / 82 (73.7 / 12.1 / 14.2%) | ✅ |

### Table 3 (p.1002) — Multilevel regression, all 5 columns

| Quantity | Manuscript | Reimplementation | Verdict |
|----------|-----------|------------------|---------|
| Table 3 coefficients + SEs (90/90 pairs across all 5 model columns) | Table 3 | shipped `allmodels_tab1.csv` = regenerated | ✅ 90/90 |
| M1 `ent_hum` (human vs AI) | 1.17 (0.07) | 1.167 (regenerated); 1.18 (Python complete-case) | ✅ |
| M1 `status_high` | 0.30 (0.05) | 0.304; 0.300 (Python) | ✅ |
| M1 `outcome_neg` | −1.10 (0.05) | −1.102; −1.103 (Python) | ✅ |
| M1 `transp_yes` | 0.53 (0.05) | 0.528; 0.518 (Python) | ✅ |
| M1 `bias_yes` | −1.05 (0.05) | −1.052; −1.046 (Python) | ✅ |
| M1 Constant | 4.42 (0.35) | 4.419 (regenerated) | ✅ |
| 5th column label | "M6: All" | is the M5 interaction model (`output_5`); ent_hum 0.77 (0.22) plus interaction rows | ⚠ (see ADV-002) |

### Prose / design / descriptive claims

| Quantity | Manuscript | Reimplementation | Verdict |
|----------|-----------|------------------|---------|
| Vignette judgments | "3,648" (p.1000) | 3468 (578×6) | ⚠ (ADV-001) |
| Respondents per deck | 23–28 | 23–28 (22 decks) | ✅ |
| Vignette universe | 3³×2⁴ = 432; minus "human+serial" = 384 | 432; exclusion E3×A1 = 48 → 384 | ✅ |
| Sampled vignettes, D-efficiency | 132, D-eff 99 | 132 distinct; D-efficiency not independently recomputed | ✅ count / ➖ D-eff |
| Number of vignettes (M1) | 3468 | 3468 | ✅ |
| ICC respondent | 0.08 | 0.0799 (crossed null model; 0.0855 without the deck term) | ✅ |
| ICC deck | 0.006 | 0.0059 (crossed null model) | ✅ |
| Mean acceptance | "exactly at midpoint 3.5" (p.1000) | 3.536, SD 1.92 (rounds to 3.5; scale midpoint is 4; 1 NA) | ≈ (wording, ADV-009) |
| Mean response time | "around 80 seconds" | 77.77 | ≈ |
| Post-hoc F: `ent_hum = ent_cp` | F=326.67, p<0.001 | F=326.6653 | ✅ |
| Post-hoc F: `agent_male = serialnr`, M1 (all agents; the model the text discusses) | F=0.4674, p>0.1 | F=0.0474 (p=0.828) | ⚠ (ADV-007) |
| Same test in M2 (AI only) | not stated | F=0.4674459 (p=0.494) | matches the reported number |
| Pooled AIC M1 / M5 | 13,131 / 13,136 | 13131.12 / 13136.12 | ✅ |
| Missing values (imputation) | "10 imputations … highest is income" | income_ppp 336 missing (56 respondents), education 12 (2), acceptance 1 | ✅ |
| M2 (AI) outcome / bias / transparency / status | −1.12 / −0.77 / 0.52 / 0.20 | −1.12 / −0.77 / 0.52 / 0.20 | ✅ |

---

## Findings

### P0 — none
No P0 blockers. The code runs, the primary data are present and valid, and all primary statistics reproduce.

### P1 — none

### P2 — medium

#### ADV-002 — Table 3 fifth column is labeled "M6: All" but contains the M5 interaction model
**What:** The fifth column of Table 3 (p.1002) is headed "M6: All," but its contents are the **M5** interaction model. The author's script orders `output_5` as the interaction model (`ent_hum:status_high + ent_cp:status_high`, `code/…R` lines 249–257) and writes `output_1..output_5` to `allmodels_tab1.csv` (line 281–284). The genuine M6 is the different "simpler model for the human agent" in the appendix (footnote 2, p.1005; `output_6` → `allmodels_tabA1.csv`). The interaction terms ("Organizational status × human," "Organizational status × CP") appear in the fifth column, confirming it is M5, yet the header says M6.
**Evidence:** Paper p.1002 header "M6: All" (5th column); interaction rows at p.1002; script lines 249–257 (`output_5` = interaction), 281–284 (writes to `allmodels_tab1.csv`); footnote 2 p.1005 defines M6 as the simpler human model in Table A1. `allmodels_tabA1.csv` (the real M6) has 12 terms including `agent_male` for human, no interactions — distinct from the fifth column of Table 3.
**Why it matters:** Reader-facing model-numbering inconsistency. A reader tracing "M6" from the text (footnote 2, p.1005) to Table 3 will land on the wrong model. It does **not** change any estimate or conclusion; the shipped data and estimates are correct.
**Suggested fix:** Relabel the fifth column of Table 3 "M5: All." (The shipped code is correct; only the paper's column header is wrong.)

#### ADV-001 — Prose says "3,648 vignette judgments" but the data contain 3,468
**What:** p.1000 states "Given the number of participants, we arrive at 3,648 vignette judgments." The dataset has **3,468** rows = 578 respondents × 6 vignettes. "3,648" is a transposition typo for 3,468 (the digits 4 and 6 are swapped).
**Evidence:** p.1000 prose; data rows = 3468; Table 3 "Number of vignettes" = 3468 (p.1002); Table 2 n = 578. `deck_check.py` confirms 578 respondents × 6 vignettes = 3468.
**Why it matters:** A numeric inconsistency between prose and table/data. It is isolated to a single descriptive sentence and does not affect any model or conclusion.
**Suggested fix:** Correct "3,648" → "3,468" in p.1000.

#### ADV-007 — Post-hoc F=0.4674 (male vs functional framing) belongs to the AI-only model M2, not to M1 (added 2026-12-01)
**What:** p.1002 (end of the M1 paragraph, which discusses M1 "based on all agent types") reports "A post-hoc test on the equality of the coefficients for male gender framing and functional framing turns out insignificant (F = 0.4674, p > 0.1)." The script computes this test (`linearHypothesis(fit,"agent_male = serialnr")`) for M1, M2 and M3. M1 gives F=0.0474 (p=0.828); M2 (AI) gives F=0.4674 (p=0.494); M3 (CP) gives F=0.0046 (p=0.946). The reported number is therefore the M2 value. The original audit (2026-11-23) matched 0.4674459 to the paper without noting which model produced it.
**Evidence:** Re-run of the author's script (scratch copy, 2026-12-01), console output of the three tests; independent shim-free check in R, averaging per-imputation Wald F from `lmer` fits on the imputed data: M1 0.049, M2 0.470. Consistent with Table 3: M1 male 0.00 (0.06) vs serial -0.01 (0.07) gives a near-zero difference; M2 -0.05 (0.11) vs -0.13 (0.11) gives a larger one. The first reported test (F=326.67, human = CP) does come from M1 and is unaffected.
**Why it matters:** A reported test statistic does not belong to the model it is placed under (Standards §7, prose vs output). The conclusion (no difference between male and functional framing) holds in all three models, so no inference changes.
**Suggested fix:** State that F=0.4674 refers to the AI model (M2), or report the M1 value F=0.0474.

### P3 — low

#### ADV-003 — Table 2 "Household income … mean 2190" is the equivalence-adjusted value, not the raw PPP income (downgraded from P2 on re-verification)
**What:** Table 2 (p.1001) reports "Household income in dollars (PPP): Mean 2190." The 2190 is the **equivalence-adjusted** income (`income_ppp / sqrt(hh_groesse)`, mean = 2190.67), not the raw PPP income (`income_ppp` mean = 3282.02). The paper's methods (p.1001) do disclose "household equivalence income adjusted for purchase power," so this is a label-consistency issue in the table, not a data error.
**Evidence:** Table 2 label "Household income in dollars (PPP)"; methods p.1001 "household equivalence income adjusted for purchase power"; `income_ppp` mean = 3282.02 vs equivalence-adjusted mean = 2190.67.
**Why it matters:** A reader comparing Table 2's "2190" against the raw variable would see a different number; the label omits the "equivalence" qualifier, and the paper never states the equivalence scale (the script divides by the square root of household size; the paper only says "household equivalence income adjusted for purchase power"). This is a table-label omission, not a contradiction, and the text discloses the adjustment, so it was downgraded from P2 to P3 (Standards §9 reserves P2 for contradictions and misdescribed methods). The mean is over the 522 respondents with income (56 missing). No effect on any model (income is only a control, coefficient 0.00).
**Suggested fix:** Change the Table 2 label to "Household equivalence income (PPP)" and name the equivalence scale (square-root scale).

#### ADV-004 — R version drift (paper R 4.3.0 vs audit R 4.6.1)
**What:** The paper reports computations in R 4.3.0 (p.1002); the audit environment has R 4.6.1. All results still reproduce exactly, so no estimate changed. This is a documented version-gap note, not a defect.
**Suggested fix:** None required; note the environment in any re-run.

#### ADV-005 — Dependency `carEx` unavailable (r-forge retired; no CRAN build)
**What:** The script's `library(carEx)` (line 22) fails because `carEx` is only on r-forge, which is being retired and has no build for R 4.6. A lossless documented shim (`code/shim_carEx.R`) provides the `mira` methods so `car::linearHypothesis` runs on pooled mice fits. The shim reproduces F=326.6653 (M1, human = CP) and gives F=0.0474 for male = serial in M1 (F=0.4674 is the M2 value, see ADV-007); the shim-free per-imputation Wald check gave 326.79 and 0.049, so the shim's pooled statistics are consistent. The shim takes p-values from a chi-square reference (`pchisq`) rather than an F reference; this does not alter any stated conclusion. No model specification or estimate changed.
**Why it matters:** A user with a modern R build cannot run the script as-shipped without the shim. It is an environment/dependency-availability issue, not a scientific error.
**Suggested fix:** Note the dependency in the package README, or reimplement the `mira` methods (as the shim does) so the script is self-contained.

#### ADV-006 — Figure PDF/PNG differ byte-wise between shipped and regenerated
**What:** `coefficientplot_fig2.pdf` (8,501 vs 8,513 bytes) and `.png` (262,230 vs 262,186 bytes) differ byte-wise, and the PNGs differ in ~4.4% of pixels (mean abs diff 8.4). The figure is built from the same `model_cp`/`model_ai`/`model_human` objects whose coefficients are byte-identical in the CSVs, so the difference is a ggplot2 4.0.3 render artifact (font/anti-aliasing), not a data difference.
**Why it matters:** Figure files are not byte-comparable due to render version; this is cosmetic and does not affect the plotted values.
**Suggested fix:** None required; note that figures are render-sensitive.

#### ADV-008 — Respondent-level covariates are imputed independently for each vignette row (added 2026-12-01)
**What:** `income_ppp` and `education_years` are respondent-level variables (constant across a respondent's 6 rows), but the script runs `mice` on the 3,468 vignette rows with default `pmm` and no clustering. In the shipped imputed data, 559 of the 560 respondent x imputation cells with missing income (56 respondents x 10 imputations) hold more than one distinct income value within the same respondent (education: 17 respondent-imputation cells). Imputed values for one person therefore differ between that person's rows, and `rowid`/`deck_nr` enter the imputation model as ordinary numeric predictors.
**Evidence:** Reading `data/..._MI.rds` (shipped and regenerated, identical): within-respondent distinct-value counts as above. The paper says only "We employ multiple imputations ... checked convergence and the distributions of the imputed data. There were no anomalies" (p.1001).
**Why it matters:** The imputation model ignores the multilevel structure and is not described in the paper. Income and education are controls, income's coefficient is 0.00 in every model and education is stable, so the key estimates are very unlikely to move, but this was not tested.
**Suggested fix:** Impute at the respondent level (or use a multilevel imputation method such as `2l.pmm`), describe the imputation model, and re-run to confirm the coefficients are unchanged.

#### ADV-009 — "Mean ... exactly at the scale's midpoint of 3.5" (added 2026-12-01)
**What:** p.1000 says the mean of the acceptance item is "exactly at the scale's midpoint of 3.5". The observed mean is 3.536 (SD 1.92, range 1-7, 1 missing). The midpoint of a 1-7 scale is 4, not 3.5.
**Evidence:** Data mean 3.5359 over 3,467 non-missing responses; response categories run from 1 to 7 (p.1000).
**Why it matters:** The sentence supports the argument that respondents had enough room to discriminate between vignettes; that argument (wide spread, mean near the middle) still holds, but "exactly" and "3.5 is the midpoint" are both inexact. Wording only.
**Suggested fix:** "The mean (3.54) lies close to the middle of the 1-7 scale."

---

## What this package already does right

1. **Full primitive source included.** The package ships the analysis data (`.rds` + `.csv` mirror, value-identical), the codebook, the complete R script, and the pre-computed result CSVs. No external source-data recompute was needed.
2. **End-to-end reproducible.** The author's script re-runs cleanly and regenerates both result CSVs **byte-for-byte** (462/462 and 72/72 cells). This is the strongest possible live-execution outcome.
3. **Exact post-hoc F-test.** The human = CP test (F=326.67) reproduces to four decimals through the pooled-Wald path; the male = serial value 0.4674 reproduces as the M2 result (ADV-007).
4. **Headline M1 coefficients reproduce in a second language.** Python/statsmodels MixedLM independently recovers the key coefficients (human 1.18≈1.17, status 0.30=0.30, outcome −1.10, transparency 0.52≈0.53, bias −1.05).
5. **Design arithmetic is internally consistent.** The 3³×2⁴=432 universe, the human×serial exclusion →384, the 132-vignette D-efficient sample, and 22 decks all check out.
6. **ICCs, AICs, and imputation counts all reproduce.** Crossed-null-model ICCs (0.08/0.006), pooled AICs (13,131/13,136), and the "10 imputations, income most missing" claim all hold.

---

## What this audit does not guarantee

- **Multiple imputation approximation.** The Python cross-check used complete-case data (3,119 rows, 520 respondents) because statsmodels MixedLM cannot easily pool 10 imputations; its Intercept estimate is a degenerate fit artifact (singular random-effects covariance), so the constant was not cross-checked in Python. The R/mice pooled constant (4.42) matches the paper. This is a limitation of the second-language recompute, not a data issue.
- **D-efficiency value (99).** The count of 132 vignettes is verified, but the D-efficiency score itself was not independently recomputed (it requires the author's D-efficient design algorithm).
- **Power claims (f²=0.02; human model "slightly underpowered").** These were not independently recomputed; they are sample-size/power statements.
- **`carEx` shim.** The F-test path uses a shim that reconstructs the pooled covariance; it is not the original `carEx` code (cross-checked on 2026-12-01 against per-imputation Wald tests, see ADV-005).
- **Figure render.** Figure files are render-sensitive (ggplot2 version); pixel differences are cosmetic and not audited for exact glyph appearance.

---

## Artifacts on disk

Working copy: `...\Social Sciences\exec_check\`
- `repro\` — untouched reference (shipped package + shim added to code)
- `run\` — clean-session live-execution output (regenerated results)
- `claims_inventory.md` — approved claim inventory (C1–C160)
- `report\` — this report + JSON artifacts

Verification scripts (temp; not preserved in `exec_check` at the time of re-verification, so the "90/90", "8/9" and Table 2 claims were re-checked with fresh scripts, which agreed where re-run): `verify_table2.R`, `icc_check.R`, `compare_paper_shipped.py`, `py_crosscheck.py`, `py_coefs.py`, `check_design.R`, `design_check2.py`, `deck_check.py`, `na_check.py`, `env.R`, `debug_shim.R`.
Run log: `...\AppData\Local\Temp\opencode\socsci_run.log` (live execution, exit code 0; file no longer present on 2026-12-01).

---

## Independent re-verification (Claude, 2026-12-01)

Method: fresh copy of `repro\` run end-to-end with Rscript 4.6.1 in a scratch folder (exit 0, 88 s); md5 comparison of the CSVs (shipped, `run\`, fresh run, untouched `extracted\` copy); `identical()` on shipped vs regenerated imputed long data; Table 3 re-parsed from the PDF with PyMuPDF word coordinates and compared per column with the CSV; data-level recompute (pandas, lme4) of Table 2, ICCs and means; per-imputation Wald tests as a shim-free check.

| Original finding / claim | Status | Evidence |
|---|---|---|
| Byte-for-byte regeneration of `allmodels_tab1.csv` and `allmodels_tabA1.csv` | **Confirmed** (precision note) | md5 `467e2e7c...` (tab1) and `fc027d36...` (tabA1) identical for shipped, `run\`, `extracted\` and my fresh run. CSV values are rounded to 2 decimals, so identity is at that precision. Figures are not byte-identical (ADV-006). The regenerated `_MI.rds` differs in bytes but its long data are `identical()`. |
| Table 3 coefficients and SEs match, all 5 columns | **Confirmed** | PDF tokens per column equal the CSV estimates and SEs (180 numbers across 5 columns; significance marks consistent with the CSV p-values), plus the n rows. Note: the report cites Table 3 as p.1002, but in the journal pagination it is on p.1003. |
| ADV-001 prose "3,648" vs 3,468 | **Confirmed** | 3,468 rows = 578 x 6; Table 3 shows 3468. P2 kept (prose vs table contradiction). |
| ADV-002 "M6: All" label is M5 | **Confirmed** | The fifth column holds ent_hum 0.77 (0.22) and the two status x entity interactions (0.26, 0.08); the text and footnote 2 define M5 as the interaction model and M6 as the human-only model of Table A1. P2 kept (reader-facing contradiction). |
| ADV-003 equivalence-adjusted income label | **Corrected** (P2 to P3) | Numbers confirmed (raw mean 3282.02, equivalence 2190.67). The methods text discloses "equivalence income", so there is no contradiction; added that the equivalence scale is undocumented in the paper. |
| ADV-004, ADV-006 | **Confirmed** | Unchanged. |
| ADV-005 carEx shim | **Corrected** | Shim reproduces the first F; p-values use chi-square; the second F claim was wrong (ADV-007). |
| "Both post-hoc F-tests reproduce to four decimals" (verdict, console log [7]) | **Confirmed for F=326.67; Retracted for F=0.4674** | M1 gives 0.04739112; 0.4674459 is the M2 (AI) result. New ADV-007 (P2). |
| Pooled AIC 13131.12 / 13136.12; ICC 0.0799 / 0.0059; imputation counts | **Confirmed** | Fresh run; lme4 crossed null model. |
| Table 2 values (gender 285/289/4, age 32.02, schooling 16.23, region 426/70/82) | **Confirmed** | Recomputed from the CSV. |
| "Mean acceptance 3.536 rounds to 3.5" (marked ≈) | **Corrected** | The midpoint of a 1-7 scale is 4; new ADV-009 (P3). |
| Python statsmodels 8/9 coefficients, D-efficiency | Not re-run | Scripts not on disk; no effect on any severity. |
| New: respondent-level covariates imputed per row | **New** ADV-008 (P3) | 559 of 560 respondent-imputation cells vary within person. |

Net result: P0 0, P1 0, P2 3 (ADV-001, ADV-002, ADV-007), P3 6 (ADV-003, ADV-004, ADV-005, ADV-006, ADV-008, ADV-009).

---

## Console log

```
==== START (status: OK) ====
[ReproAI check] Schenk, Mueller & Keiser (2024) — Social Status and the Moral Acceptance of AI
Package: Zenodo 13850549; size 501,944 B; MD5 94A3888A9623ABB08A4D728A110289FD
Engine: REPRO_STANDARDS.md v1 | Mode: live execution + 2nd-language recompute
Environment: R 4.6.1 (mice 3.19.0, lme4 2.0.6, lmerTest 3.2.1, broom.mixed 0.2.9.7,
  parameters 0.29.2, car 3.1.5, here 1.0.2, ggplot2 4.0.3) | Python 3.8.10 (statsmodels 0.14.1)

[1] Data verified: 3468 rows = 578 respondents x 6 vignettes.
[2] Entity counts: E1(CP)=1261, E2(AI)=1262, E3(Human)=945 — matches Table 3.
[3] Table 2 descriptives reproduced (gender 285/289/4, age 32.02, edu 16.23, region 426/70/82).
[4] Design: 3^3x2^4=432; human(E3)xserial(A1) exclusion -> 384 universe; 132-vignette sample; 22 decks.
[5] ICCs (crossed null): respondent 0.0799 (~0.08), deck 0.0059 (~0.006). Confirmed.
[6] Post-hoc F (ent_hum=ent_cp): 326.6653 (paper 326.67).  Confirmed.
[7] Post-hoc F (agent_male=serialnr): M1 0.0474; the paper's 0.4674 equals the M2 (AI) value 0.4674459. CORRECTED 2026-12-01 (ADV-007).
[8] Pooled AIC: M1=13131.12 (13,131), M5=13136.12 (13,136).  Confirmed.
[9] Live run: author R script executed end-to-end (clean session), exit code 0.
[10] Regenerated allmodels_tab1.csv byte-IDENTICAL to shipped (462/462 cells).
[11] Regenerated allmodels_tabA1.csv byte-IDENTICAL to shipped (72/72 cells).
[12] Figure PDF/PNG differ byte-wise (render artifact; underlying coefficients identical).
[13] Python MixedLM (complete-case) M1 key coefs match: hum 1.18, status 0.30, outcome -1.10,
     transp 0.52, bias -1.05. (Intercept degenerate in statsmodels; R/mice pooled = 4.42.)
[14] Findings: ADV-001 (prose "3,648" vs 3468), ADV-002 (Table 3 col5 label M6 but is M5),
     ADV-003 (Table 2 income is equivalence-adjusted), ADV-004 (R 4.3.0 vs 4.6.1),
     ADV-005 (carEx unavailable, lossless shim used), ADV-006 (figure render diff),
     ADV-007/008/009 added 2026-12-01.
[15] Verdict (corrected 2026-12-01): P0=0, P1=0, P2=3 (ADV-001/002/007), P3=6 (ADV-003/004/005/006/008/009).
==== END (status: OK) ====
```
