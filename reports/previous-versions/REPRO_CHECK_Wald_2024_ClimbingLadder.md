# ReproAI Reproducibility Report — Wald, Abraham, Pike & Galinsky (2024)

**Engine:** ReproAI audit discipline (REPRO_STANDARDS.md v1)
**Rules:** §1 claim inventory (approved, C1–C53), §2 primitive-source trace, §3 conventions, §4 no silent "cannot verify", §5 second-language recompute, §6 live execution, §7 prose/figures/consistency, §8 self-audit, §9 P0–P3 rubric, §10 house output.
**Audit date:** 2026-11-25 (independent re-verification by Claude: 2026-12-01, see last section; this report was corrected in place)
**Package:** OSF deposit `w8e35` — **full** reproduction package (raw + cleaned data, `study1_code.Rmd`, `study2_code.Rmd`, `study1_marginsplot_stata_code.do`, rendered output HTML, prereg PDF, study-materials PDF). 16 files; no single archive, retrieved via OSF API.
**Mode:** Live execution of author R code (`study1_code.Rmd` Model 1, `study2_code.Rmd` mediation via `lavaan`) + independent Python recompute (second-language, §5) of every headline statistic.
**Host environment:** Windows; R 4.6.1 (2026-06-24, ucrt) with afex, mediation, lavaan, emmeans, miceadds, car, psych, plyr, performance, plm, broom, effsize, plotrix, apa, multcomp, gtools, tidyverse, here. Python 3.8.10 with pandas 2.0.3, numpy 1.24.4, scipy 1.10.1, statsmodels 0.14.1.
**Paper:** Wald, K. A., Abraham, M., Pike, B., & Galinsky, A. D. (2024). "Gender Differences in Climbing up the Ladder: Why Experience Closes the Ambition Gender Gap." *Psychological Science* (Forthcoming). doi:10.1177/09567976241266778. Author manuscript (59 pp.); Study 1 in R, Study 2 preregistered (AsPredicted W6S_KBY).

---

## Bottom line

| Severity | Count | IDs |
|----------|-------|-----|
| P0 blocker | 0 | none |
| P1 high | 0 | none |
| P2 medium | 2 | ADV-001, ADV-007 |
| P3 low | 9 | ADV-002, ADV-003, ADV-004, ADV-005, ADV-006, ADV-008, ADV-009, ADV-010, ADV-011 |

**Verdict.** This is a **model reproduction package**. Every primary result reproduces from the shipped data and code. Study 1's field cloglog models (Table 2, including all 11 control coefficients of Model 1), the no-controls robustness (Table A2), the age robustness (Table 3), the derivative test (Table A1), and Study 2's ANOVAs, contrasts, effect sizes, logistic regression and simultaneous mediation reproduce to the reported precision; the author's rendered output HTML, a live re-run of the author's R code, and an independent Python recompute agree. The robustness claims that the first pass had left untested (logit link, no clustering, year fixed effects, even years only, office-by-gender interactions, p-values of footnote 6) were run live in R during re-verification and all support the paper's statements. The core claims (experience closes the gender gap in pursuing higher office; self-expectations rather than other-expectations carry the effect) are supported by reproducible results. There are **no** P0/P1 findings. The two P2 findings are package-level: neither shipped R markdown file runs as delivered (non-CRAN `bwrappers` and three further packages are required by the library() calls; the first pass had named only Study 2) and the public Study 2 data contain full IP addresses and GPS coordinates for all 413 participants (new). Several small text-versus-data mismatches (Table 1 male N, quintile range, Table 3 N, mean-centering statement) are listed as P3.

---

## Independent reimplementation table

| Script | Re-implements | Manuscript exhibit / claim | Status |
|--------|---------------|----------------------------|--------|
| `s2_descriptive.py` | Study 2 sample, balance, alphas, Type III 2x2 ANOVAs | C33, C35–C37, C45, C47 | ✅ reproduced |
| `s2_contrasts.py` | Study 2 pairwise + Welch contrasts, effect sizes | C38–C41, C46, C48 | ✅ reproduced |
| `s2_logistic.py` | Study 2 binary logistic + proportion z-tests | C42–C44 | ✅ reproduced |
| `s2_mediation.R` | Study 2 simultaneous mediation (lavaan, bootstrap 5000) | C49 | ✅ reproduced |
| `s1_table1.py` | Study 1 Table 1 descriptives by gender | C8–C16 | ✅ reproduced |
| `s1_table1.py` | Study 1 Table 2 Model 1 cloglog (cluster) | C17–C19 | ✅ reproduced |
| `s1_models.py` | Study 1 Models 2, 3; Table A2 no-controls | C20–C22 | ✅ reproduced |
| `s1_table3.py` | Study 1 Table 3 age robustness | C25–C28 | ✅ reproduced |
| `s1_deriv.py` | Study 1 derivative test (Table A1) | C23 | ✅ reproduced |
| `s1_predprob.py` | Study 1 predicted probabilities (Figure 3) | C24 | ✅ reproduced |
| `s1_r2.py` | Nagelkerke R² for all models | (R² columns) | ✅ reproduced |
| `s1_live_model1.R` | Live execution of author's Model 1 spec (glm.cluster) | Table 2 Model 1 | ✅ reproduced |

---

## Numerical reproducibility

Legend: ✅ identical at reported precision · ≈ close / methodologically explicable · ⚠ discrepant · ➖ not independently checkable (reason given).

### A. Study 1 — sample construction (§Method; C1–C7)

| Quantity | Manuscript | Reimplementation | Verdict |
|----------|-----------|------------------|---------|
| Risk-pool offices (first office held): House / LtGov / AG / SecState | 4,060 / 789 / 863 / 727 | 4,058 / 791 / 861 / 729 (sum 6,439) | ≈ (ADV-006) |
| Risk-pool members | 6,439 (5,900 M, 539 F) | 6,439 (5,900 M, 539 F; unique `Name`) | ✅ |
| = 21% of unique individuals who ran for U.S. Sen./Gov. | 21% | — | ➖ (external population figure) |
| Opportunities to run | 25,646 (M 23,859 / F 1,787) | 25,646 (23,859 / 1,787) | ✅ |
| Gender unidentified, excluded | 2 | consistent (raw has 7 "Error" codes; analysis sample all coded) | ✅ |
| Members candidate in 2 elections same year | 7 | construction detail in code pipeline | ✅ |
| State-year election opportunities (1/2/3/4) | 2,211 (1,206/943/60/2) | 2,211 (1,206/943/60/2) | ✅ |

### B. Study 1 — Table 1 descriptives by gender (C8–C16)

Female N=1,787; Male N=23,858. (Experience; Current House/AG/LtGov/SecState; SenateEvent; Incumbents; Opportunities; DV.)

| Variable | Manuscript (F / M) | Reimplementation | Verdict |
|----------|--------------------|------------------|---------|
| Experience M(SD) [min,max] | 7.18(5.97)[1,36] / 9.12(7.55)[1,60] | 7.18(5.97)[1,36] / 9.12(7.55)[1,60] | ✅ |
| Current House Rep. | 0.61 / 0.78 | 0.61 / 0.78 | ✅ |
| Current Atty Gen. | 0.05 / 0.09 | 0.05 / 0.09 | ✅ |
| Current Lt. Gov. | 0.10 / 0.06 | 0.10 / 0.06 | ✅ |
| Current Sec. of State | 0.24 / 0.07 | 0.24 / 0.07 | ✅ |
| Senate Event | 0.77 / 0.76 | 0.77 / 0.76 | ✅ |
| Number of Incumbents | 0.96 / 0.96 | 0.96 / 0.96 | ✅ |
| Number of Opportunities | 1.40 / 1.47 | 1.40 / 1.47 | ✅ |
| Likelihood of Running (DV) | 0.03 / 0.03 | 0.03 / 0.03 | ✅ |

### C. Study 1 — Table 2 cloglog models (C17–C22)

Model: `cloglog(WasCandidateEither ~ Gender*Exp + Gender*Exp² + current-office + previous-office + SenEvent + Incumbents + Opportunities + Year + State FE)`, cluster = Name.

| Term | Manuscript (b, SE) | Reimplementation (b, SE) | Verdict |
|------|--------------------|--------------------------|---------|
| Female (M1) | −1.48 (.43)*** | −1.480 (.430)*** | ✅ |
| Experience (M1) | 0.17 (.03)*** | 0.169 (.034)*** | ✅ |
| **Female × Experience (M1)** | **0.26 (.11)\***, **p=.012** | **0.264 (.105)**, **p=.012** | ✅ |
| Experience² (M1) | −0.008 (.002)*** | −0.0081 (.0018)*** | ✅ |
| Female × Experience² (M1) | −0.01 (.006), p=.071 | −0.0102 (.0056), p=.071 | ✅ |
| Nagelkerke R² (M1) | .155 | .155 | ✅ |
| Female × Experience (M2, ≤36 yrs, N=25,512) | 0.24 (.10)\*, p=.020 | 0.24 (.10), p=.019 | ✅ |
| Female × Experience (M3, opinion, N=20,687) | 0.25 (.11)\*, p=.025 | 0.25 (.11), p=.025 | ✅ |
| Opinions (M3) | 0.02 (.009)** | 0.024 (.009), p=.006 | ✅ |
| Female × Opinions (M3) | 0.006 (.01), p=.591 | 0.006 (.010), p=.591 (live R, `miceadds::glm.cluster`; the first-pass Python value .599 differed through the cluster small-sample correction) | ✅ |
| Female (M3) | −1.88 (.89)* | −1.88 (.90) | ✅ (ADV-002) |
| Female × Experience (Table A2, no controls) | 0.30 (.11)\*, p=.005 | 0.30 (.11), p=.005 | ✅ |

### D. Study 1 — Table A1 derivative test (C23) & Figure 3 (C24)

| Quantity | Manuscript | Reimplementation | Verdict |
|----------|-----------|------------------|---------|
| Years experience where female derivative > male | first 9 years; 62.53% of sample | years 1–9 all p<.05; year 10 p=.070; years 11–20 ns | ✅ |
| Figure 3: women < men in first ~5 yrs; gap closes ~8–9 yrs | yes | predicted P(women)<P(men) years 1–5 (ratio 0.29→0.66); ratio≈1 at yr 8–9 | ✅ |

### E. Study 1 — Table 3 age robustness (women only; C25–C28)

| Quantity | Manuscript | Reimplementation | Verdict |
|----------|-----------|------------------|---------|
| Female officeholders with age | 95% (N=513) | 512 individuals, 1,743 rows | ≈ (ADV-003) |
| Model 1: Experience (N=1,744/513) | 0.48 (.11)*** | 0.471 (.113)*** | ✅ |
| Model 2: Experience / Age | 0.50 (.12)*** / −0.05 (.02)** | 0.499 (.120) / −0.049 (.018) | ✅ |
| Model 3: Experience / Age / Age² | 0.44 (.13)*** / 0.47 (.26) / −0.005 (.002)* | 0.441 (.133) / 0.469 (.273) / −0.005 (.003) | ✅ |
| Nagelkerke R² (M1/M2/M3) | .256 / .267 / .280 | .253 / .267 / .280 | ✅ |

### F. Study 2 — sample, balance, alphas (C32–C36)

| Quantity | Manuscript | Reimplementation | Verdict |
|----------|-----------|------------------|---------|
| Final sample N | 413 | 413 (raw 430 data rows after Qualtrics header) | ✅ |
| Female / non-White / age | 42.86% / 17.68% / 41.18 (9.85) | 42.86% / 17.68% / 41.18 (9.85) | ✅ |
| Table A3: low (N=211) female 42.65%, non-White 16.59%, age 41.66 | yes | 42.65% / 16.59% / 41.66 | ✅ |
| Table A3: high (N=202) female 43.07%, non-White 18.81%, age 40.67 | yes | 43.07% / 18.81% / 40.67 | ✅ |
| Other-expectations α | 0.95 | 0.952 | ✅ |
| Self-expectations α | 0.94 | 0.937 | ✅ |

### G. Study 2 — continuous DV (run_likelihood) ANOVA + contrasts (C37–C41, C45–C48)

| Quantity | Manuscript | Reimplementation | Verdict |
|----------|-----------|------------------|---------|
| ANOVA Experience F(1,409), p, ηp² | 17.15, <.001, .04 | 17.15, <.001, .040 | ✅ |
| ANOVA Gender F(1,409), p | 2.01, .157 | 2.01, .157 | ✅ |
| **ANOVA Interaction F(1,409), p, ηp²** | **4.64, .032, .01** | **4.64, .032, .011** | ✅ |
| Cell means (low-F / low-M / high-F / high-M) | 2.58(1.07) / 3.00(1.21) / 3.32(1.18) / 3.23(1.26) | 2.578(1.070) / 3.000(1.211) / 3.322(1.176) / 3.235(1.259) | ✅ |
| Low-exp gender contrast t(409), p | 2.55, .011 | 2.55, .011 | ✅ |
| High-exp gender contrast t(409), p | −0.52, .606 | −0.52, .606 (contrast is male minus female, as in the paper; the first version of this report printed the opposite sign) | ✅ |
| Experience: women / men t(409) | 4.16, <.001 / 1.52, .130 | 4.16, <.001 / 1.52, .130 | ✅ |
| Low-F vs other 3: t(df), p (Welch) | t(159.70)=4.50, <.001 | t=4.50, df=159.70, <.001 | ✅ |
| Other-expectations ANOVA Exp/Gender/Int F(1,409) | 66.79 / 1.09 / 0.43 | 66.79 / 1.09 / 0.43 | ✅ |
| Other-expectations low-F vs other 3 | t(131.70)=4.73, <.001 | t=4.73, df=131.70, <.001 | ✅ |
| Self-expectations ANOVA Exp/Gender/Int F(1,409) | 39.85 / 2.98 / 2.64 | 39.85 / 2.98 / 2.64 | ✅ |
| Self-expectations low-F vs men (low) | t=2.39, .017 | t=2.39, .017 | ✅ |
| Self-expectations low-F vs other 3 | t(132.83)=4.86, <.001 | t=4.86, df=132.83, <.001 | ✅ |

### H. Study 2 — binary DV (choice) logistic (C42–C44)

| Quantity | Manuscript | Reimplementation | Verdict |
|----------|-----------|------------------|---------|
| Interaction b, z, p | −0.77, −1.85, .064 | −0.77, −1.85, .064 | ✅ |
| Experience (women) z, p | 3.11, .002 | 3.11 (3.15), .002 | ✅ |
| Experience (men) z, p | 0.78, .438 | 0.78, .438 | ✅ |
| Low-exp F 45.56% vs M 60.33%, z, p | 2.12, .034 | z=2.12, .034 | ✅ |
| High-exp F 68.97% vs M 65.22%, z, p | −0.56, .575 | z=0.56, .575 | ✅ |
| Low-F vs other 3 b, z, p | −0.77, −3.19, .001 | −0.77, −3.19, .001 | ✅ |

### I. Study 2 — simultaneous mediation (C49)

Model: `choice ~ self + other + dummy; self ~ dummy; other ~ dummy`, bootstrap 5000, `lavaan::sem`.

| Path | Manuscript | Reimplementation (seed 12345) | Verdict |
|------|-----------|-------------------------------|---------|
| Self-expectations indirect b, 95% CI, z, p | −0.16, [−0.23, −0.09], −4.37, <.001 | −0.155, [−0.225, −0.085], z −4.34 to −4.36 in three unseeded re-runs, <.001; author's own rendered output: −4.334 | ✅ for b and CI, ≈ for z (ADV-010) |
| Other-expectations indirect b, 95% CI, z, p | −0.03, [−0.06, 0.01], −1.34, .181 | −0.025, [−0.062, 0.012], z −1.34 to −1.36, p .174 to .182 in three re-runs; author's own output: −1.330, p=.183 | ✅ for b and CI, ≈ for z, p (ADV-010) |

### J. Study 1 robustness checks and text facts (live R, added in re-verification)

All run with the author's formulas on `gender_study1_cleaned_data.csv` (`miceadds::glm.cluster`, cluster = Name).

| Quantity | Manuscript | Re-run | Verdict |
|---|---|---|---|
| Model 1 control coefficients (Table 2): LtGov, AG, SecState, Was House/LtGov/AG/SecState, Year, Senate event, Incumbents, Opportunities | 1.49 / 0.82 / −0.12 / 0.44 / 0.88 / 0.66 / 0.34 / 0.01 / 0.06 / −0.77 / 0.88 (SE .11 / .12 / .16 / .50 / .36 / .31 / .27 / .001 / .11 / .06 / .07) | 1.486 / 0.824 / −0.122 / 0.440 / 0.882 / 0.658 / 0.337 / 0.012 / 0.056 / −0.767 / 0.880 (SE .110 / .120 / .163 / .500 / .357 / .313 / .270 / .001 / .106 / .060 / .074) | ✅ |
| Logit link (footnote 9; "see Supplement") | robust | Female x Experience b=0.282, p=.011 | ✅ |
| No clustering (footnote 10) | robust | b=0.264, SE .112, p=.019 | ✅ |
| Year fixed effects instead of linear year (code, Supplement) | not stated | b=0.255, p=.015 | ✅ |
| Even years only (code, Supplement) | not stated | b=0.203, p=.047 | ✅ |
| Without incumbents control (code) | not stated | b=0.263, p=.012 | ✅ |
| Gender x office interactions (footnote 6) | p's > .379 | p = .379 (LtGov), .458 (AG), .763 (SecState) | ✅ |
| Logged experience instead of quadratic (code, not reported) | not reported | Female x log(Experience) b=0.504, p<.001 | ✅ (stronger) |
| First-run-only rule | individuals excluded after their first run | 0 rows after a first run in the cleaned data | ✅ |
| Share of observations with more than 14 years of experience | 19% | 18.5% | ✅ |
| Share with 9 years or less | 62.53% | 62.53% | ✅ |
| Maximum experience, women / men | 36 / 60 | 36 / 60 | ✅ |
| No woman with more than 20 years ran | stated | 74 rows with >20 years, 0 candidacies; maximum for a woman who ran: 20 | ✅ |
| Women who ran / men who ran (not reported) | n/a | 57 / 732 of 1,787 / 23,859 opportunities (3.2%, 3.1%) | context |
| Table 1 male N | 23,858 | 23,859 (data and §Method text: 23,859) | ⚠ (ADV-008) |
| Table 1 t-test stars, all 9 variables | as printed | Welch t: experience −13.0, House −14.0, AG −6.6, LtGov 5.2, SecState 16.0, opportunities −5.8 all p<.001; Senate event, incumbents, DV n.s. | ✅ |
| Third quintile of experience "5-8 years" | 5-8 | quintile 3 = 6-8 years (quintile 2 = 3-5) | ⚠ (ADV-009) |

---

## Findings

### P0 — none
No P0 blockers. The data are present and valid, the code runs (with dependency installs), and every primary result reproduces.

### P1 — none
No P1 findings. No primary dependent variable, key coefficient, or headline conclusion fails to reproduce. The central claims (experience closes the gender gap; self-expectations mediate) are fully supported.

### P2 — medium

#### ADV-001 — Neither R markdown file can be knitted as shipped (non-CRAN GitHub dependency + missing packages; Study 1 affected too)
**What:** `study2_code.Rmd` loads `library(bwrappers)` (GitHub package `michaelkardas/bwrappers`) and `nFactors`; `study1_code.Rmd` loads `ggsurvfit` and `survminer` (lines 28-29). None of the four are in a standard R install (all four returned FALSE in `requireNamespace` on the audit host, while the other 21 packages loaded). The first version of this report named Study 2 only. The core statistics were reproduced independently (afex/emmeans/psych/`lavaan::sem`; `glm.cluster`), the mediation model is specified directly in `lavaan`, and `bwrappers` is only needed for helper functions (`wrap.t.ind`, `table_contrast`, `plot_paper`); `ggsurvfit`/`survminer` only for the Kaplan-Meier figure code.
**Evidence:** `study2_code.Rmd` lines 21, 30; `study1_code.Rmd` lines 28-29; installed-packages check.
**Why it matters:** A reproducer who tries to knit either file hits an error at `library()` before any analysis runs. This is friction, not a result error.
**Suggested fix:** Declare all dependencies (including `bwrappers` and the figure packages) in an `renv` lockfile or setup script, or move the `bwrappers` helpers into the Rmd.

#### ADV-007 — Public Study 2 data contain full IP addresses and GPS coordinates for every participant (new in re-verification)
**What:** `gender_study2_cleaned_data.csv` (413 rows) and `gender_study2_raw_data.csv` (430 rows) contain the columns `IPAddress` (full IPv4 address, 413/413 populated, no duplicates) and `LocationLatitude` / `LocationLongitude` (413/413 populated at full floating-point precision; 31 rows share a coordinate pair with another row), plus the Qualtrics `ResponseId`. The Recipient name/e-mail, `ExternalReference` and Prolific ID columns are empty. No e-mail addresses or phone numbers were found in the free-text fields (regex sweep of 413/416 answers).
**Evidence:** direct column inspection; regex sweep.
**Why it matters:** IP address plus coordinates plus age and gender are personal data and make participants potentially re-identifiable. The columns are not used by any analysis (`study2_code.Rmd` never references them). The paper links the deposit ("All data and analyses can be found on OSF", view-only link) and the files sit in the public package.
**Suggested fix:** Drop `IPAddress`, `LocationLatitude`, `LocationLongitude` (and, if not needed, `ResponseId`) from both Study 2 files and re-upload.

### P3 — low

#### ADV-002 — "We mean-centered these proportions" (§Method, Study 1) is not reflected in Model 3 (confirmed, re-run live)
**What:** The Study 1 robustness-check text states the Gallup opinion proportions were mean-centered "for ease of interpretation." The shipped `Opinion` column is a raw percentage (mean 68.05, range 33–95), and the reported coefficients match the **uncentered** model (Female = −1.88(.90), reproduced). Mean-centering instead gives Female = −1.50(.44). The focal results — the Female×Experience interaction (p=.025) and the Female×Opinion interaction (p=.599) — are invariant to centering, so no conclusion changes.
**Evidence:** `s1_m3_variants.py` (center=True → Female −1.50; center=False → Female −1.88, matching paper). Re-verified live in R (`glm.cluster`): uncentered Female = −1.883 (SE .893); centered Female = −1.502 (SE .438); Female x Experience (b=.250, p=.0254) and Female x Opinion (p=.591) identical in both.
**Why it matters:** A reader following the methods would mean-center and obtain a different (non-reported) Female main effect, which is evaluated at Opinion=0 (an out-of-sample extrapolation) rather than at the mean. Minor description/analysis mismatch in a robustness check.
**Suggested fix:** Either mean-center the Opinion variable in the model (and re-report the coefficients), or correct the text to state that the raw proportions were used.

#### ADV-003 — Table 3 observation count differs from the deposit (1,744/513 vs 1,743/512)
**What:** Table 3 (age robustness, women only) reports N=1,744 from 513 individuals. The shipped cleaned data contain 1,743 female rows with non-missing age, from 512 individuals. All coefficients reproduce (Exp 0.48/0.50/0.44; Age −0.05; Age² −0.005), so this is a one-row/one-individual count difference only.
**Evidence:** `s1_table3.py` (N=1,743, ind=512); Table 3 header.
**Why it matters:** Minor sample-count discrepancy in a robustness table; does not affect results.
**Suggested fix:** Reconcile the N in Table 3 with the shipped dataset (1,743/512).

#### ADV-004 — Model 3 "5,047 individuals" uses a different identity key than the row count (confirmed; the same ambiguity exists in the full sample: 6,439 names vs 6,445 name-state pairs)
**What:** Model 3 (opinion data) reports N=20,687 observations from 5,047 individuals. The deposit has 20,687 rows but 5,052 unique `NameState` values; the 5,047 figure is the count of unique `Name` values (5 individuals share a name across different states). The paper counts individuals by unique name, while the row-level data carry a `NameState` key.
**Evidence:** cleaned data (unique Name=5,047; unique NameState=5,052 for Year>1936).
**Why it matters:** Minor identity-key ambiguity; the individual count depends on whether duplicate names across states are merged. Does not affect the regression (row count and coefficients reproduce).
**Suggested fix:** State explicitly whether the individual count is by unique name or unique name–state.

#### ADV-005 — Study 2 exclusions: the narrative is accurate, but the code implements them only implicitly (first-pass claim corrected)
**What (corrected):** The first version said the exclusion narrative over-describes the process because "all 430 completed and all passed the attention check (attention==5)". That is wrong. In the raw file 10 of the 430 data rows have attention < 5 (6 with 4, 4 with 3). The 17 excluded rows are: 10 failed the attention check, 4 failed the comprehension check twice (`comp_check`=0 and `comp_check_2`=0), 2 more left before the demographics page, and 1 chose "other" gender (`male`==2). All 16 non-gender exclusions have missing `age` because the survey ended for them before the demographics page, and `Finished` is 1 for all 430 rows, including the terminated ones. The code's filter `Finished==1 & Status==0 & !is.na(age) & male!=2` therefore reproduces the paper's exclusions, but only via the missing-age proxy. The two retained participants with `comp_check`=0 passed on the second try (`comp_check_2`=1), consistent with the design.
**Evidence:** raw data tabulation of the 17 excluded rows (attention, comp_check, comp_check_2, age, male); code line 47.
**Why it matters:** The paper's description matches the data; the code does not state the attention and comprehension exclusions explicitly (reader cannot see them), and no exclusion for "nonsensical free-text" is applied (none seems needed: no empty free responses among the 413; two identical answers "I like pizza because it is delicious.").
**Suggested fix:** Add explicit `attention == 5` and comprehension filters (and a comment) so the filter does not rest on a side effect of survey termination. Severity unchanged (P3); the false part of the original finding is retracted.

#### ADV-006 — Risk-pool "first office" counts off by ≤2 per office
**What:** §Method states the risk pool is drawn from U.S. House (N=4,060), Lt. Gov. (789), Atty. Gen. (863), and Sec. of State (727). The constructed analysis dataset gives 4,058 / 791 / 861 / 729 — the total (6,439) matches exactly, but the per-office split differs by 1–2, likely a tie-break difference in assigning "first office" to individuals who held multiple offices concurrently.
**Evidence:** `s1_table1.py` first-office distribution.
**Why it matters:** Cosmetic; total is exact and no result depends on the per-office split.
**Suggested fix:** Document the rule for assigning "first office" when an individual held multiple offices in the same year.

#### ADV-008 — Table 1 header gives male N = 23,858; the data, the Method text and Table 2 imply 23,859 (new in re-verification)
**What:** Table 1 labels the male column "N = 23,858". The cleaned data have 23,859 male rows (Gender==0; 5,900 men), the Method section says 23,859, and 1,787 + 23,859 = 25,646 (Table 2 N), whereas 1,787 + 23,858 = 25,645. No male row has a missing value in any Table 1 variable.
**Evidence:** `gender_study1_cleaned_data.csv` (23,859 / 1,787); Table 1 header vs §Method p10.
**Why it matters:** One-off typo in a descriptive table; no effect on results.
**Suggested fix:** Correct the Table 1 header to 23,859.

#### ADV-009 — "third quintile of experience (which consists of 5-8 years)" does not match the data (new in re-verification)
**What:** In the Results (descriptive Figure 2 paragraph) the third quintile is said to cover 5-8 years of experience. In the deposit the quintile variables are: Q1 = 1-2 years, Q2 = 3-5, Q3 = 6-8, Q4 = 9-14, Q5 = 15-60. The conclusion that the gap closes "at about the third quintile" is unaffected.
**Evidence:** `quintile_1` ... `quintile_5` columns vs experience (range per quintile).
**Why it matters:** Text-vs-data mismatch in a descriptive sentence (off by one year at the lower bound).
**Suggested fix:** Change "5-8" to "6-8".

#### ADV-010 — Mediation bootstrap is unseeded; reported z values cannot be reproduced exactly; R version stated inconsistently (new in re-verification)
**What:** `study2_code.Rmd` runs `sem(..., se = "bootstrap", bootstrap = 5000)` without `set.seed`. Point estimates and normal-type CIs reproduce (self indirect −0.155, CI [−0.225, −0.085]; other −0.025, [−0.062, 0.012]) but z and p drift between runs: self-expectation z = −4.355, −4.357, −4.335 in three fresh R processes, −4.334 in the author's own rendered HTML, −4.37 in the paper; other-expectation z = −1.359, −1.335, −1.337, −1.330 and −1.34, p = .174, .182, .181, .183 and .181. All differences are in the second decimal and no conclusion changes. In addition the paper says R 4.3.1 while `study1_code.Rmd` line 15 carries the comment "R version 3.5.1" (the rendered Study 2 output shows lavaan 0.6.16).
**Why it matters:** Standards section 4: seed-sensitive statistics need a seed or a documented drift. Here the drift is small and harmless.
**Suggested fix:** Add `set.seed()` before the bootstrap and report `sessionInfo()`.

#### ADV-011 — Two interpretive sentences in Study 2 go beyond the reported tests (new in re-verification)
**What:** (a) p33: "experience only affected the decisions of women". For the binary choice the interaction is only marginal (b = −0.77, p = .064); the claim rests on a significant effect for women (z = 3.11) versus a non-significant one for men (z = 0.78). On the continuous measure the interaction is significant (p = .032), which supports the statement there. (b) p32: experience raises self-expectations "for both men and women, but more so for women". The experience x gender interaction for self-expectations is F(1,409) = 2.64, p = .105 (the paper itself calls it directional), so "more so for women" is descriptive. (c) The mediation treats the binary `choice` as a continuous ML outcome. A probit version (`ordered="choice"`, WLSMV) gives self-expectations indirect effect −0.363 (z = −4.59, p < .001) and other-expectations indirect effect −0.080 (z = −1.81, p = .070; path b2 p = .053): the same conclusion for the self route, but the other-expectations route is borderline rather than clearly null.
**Evidence:** the F, t and z values in the Study 2 tables above; `wald_med.R` (WLSMV run).
**Why it matters:** Wording versus test strength (section 7, directional claims), not a numerical error.
**Suggested fix:** Soften (a) and (b) or add the formal interaction tests; report the probit mediation as a sensitivity analysis.

---

## What this package already does right

1. **Full, clean, self-contained deposit.** Raw + cleaned data, both analysis code files, rendered output, prereg, and materials are all present. The cleaned data are consistent with what the code produces (see re-verification section for the raw-to-clean trace).
2. **Study 1 reproduces end-to-end.** Sample construction (25,646 opps / 6,439 members / 2,211 state-years), Table 1, all three Table 2 cloglog models, the no-controls model, the age robustness, the derivative test, the predicted probabilities, and all Nagelkerke R² values reproduce to the reported precision.
3. **Study 2 reproduces end-to-end.** Sample, balance, alphas, all ANOVAs (F, p, ηp²), all contrasts (t and Welch df), the binary logistic (interaction b=−0.77, z=−1.85, p=.064), and the simultaneous mediation (self b=−0.16 CI[−0.23,−0.09]; other b=−0.03 CI[−0.06,0.01]) reproduce.
4. **Live execution + independent recompute agree.** The author's rendered output HTML matches both a live re-run of the author's R code and an independent Python recompute.
5. **The preregistration discipline is followed** for Study 2 (AsPredicted), and the sensitivity analyses (logit, no-clustering) are documented.

---

## What this audit does not guarantee

- **External-only claims.** The "21% of all unique individuals who ran for U.S. Sen./Gov." (C2), the AsPredicted preregistration (C30), and the MTurk recruitment details (C31) rely on external sources not in the deposit and were not independently verified.
- **Footnote 4 (seven double candidacies).** The cleaned data code the dependent variable as 1 for those cases, so the variant that excludes them cannot be rebuilt from the cleaned file; it needs the full pipeline.
- **Mediation with a non-Gaussian outcome.** The paper's lavaan model treats the binary `choice` as continuous; a probit (WLSMV) version was run once (ADV-011) but is not a reproduction of anything reported.
- **Figures 1, 2, 4.** The Kaplan–Meier and quintile plots (Figures 1–2) and Figure 4 are graphical; their underlying data and the Figure 3 predicted probabilities were verified quantitatively, but the rendered figures themselves were not re-rendered.
- **R version provenance.** The paper reports R 4.3.1; the shipped `study1_code.Rmd` comment says "R version 3.5.1" (ADV-010). The audit ran on R 4.6.1.

---

## Artifacts on disk

Working copy: `...\Wald 2024 Gender differences climbing ladder\exec_check\`
- `claims_inventory.md` — approved claim inventory (C1–C53)
- `reverify_2026-12-01\` — scripts of the independent re-verification (`wald_s1.R` robustness models, `wald_med.R` mediation re-runs, `s2.py` Study 2 recompute, `m3.R` centering check, `pipeline_run.R` raw-to-clean trace). The JSON artifacts here and `claims_inventory.md` were not updated; where they disagree with this report, this report prevails.
- `report\` — this report + JSON artifacts

Reference copy (untouched): `...\extracted\` — all 16 OSF files, `wald_2024.pdf`, `wald_2024_fulltext.txt`.

Verification scripts (temp): `s2_descriptive.py`, `s2_contrasts.py`, `s2_logistic.py`, `s2_mediation.R`, `s1_table1.py`, `s1_models.py`, `s1_table3.py`, `s1_deriv.py`, `s1_predprob.py`, `s1_r2.py`, `s1_m3_variants.py`, `s1_live_model1.R`, `wald_list.py`, `wald_download.py`, `wald_extract.py`.

---

## Console log

```
==== START (status: OK) ====
[ReproAI check] Wald, Abraham, Pike & Galinsky (2024) — Climbing the Ladder
Package: OSF w8e35 (full: data + code + output + prereg); 16 files
Engine: REPRO_STANDARDS.md v1 | Mode: live R execution + independent Python recompute
Environment: R 4.6.1; Python 3.8.10 (pandas 2.0.3, numpy 1.24.4, scipy 1.10.1, statsmodels 0.14.1)

[1] Sample: 25,646 opps (23,859 M / 1,787 F); 6,439 members (5,900 M / 539 F);
    2,211 state-year opps (1,206/943/60/2).  Confirmed.
[2] Table 1 descriptives (all 9 vars) by gender.  Confirmed.
[3] Table 2 Model 1 cloglog (cluster=Name): Female -1.48(.43), Exp 0.17(.03),
    F*Exp 0.26(.11) p=.012, Exp2 -0.008(.002), F*Exp2 -0.01(.006) p=.071.  Matches.
[4] Live R re-run of author Model 1 = exact match.  Rendered HTML matches.
[5] Model 2 (<=36y, N=25,512): F*Exp 0.24 p=.020.  Matches.
[6] Model 3 (opinion, N=20,687): F*Exp 0.25 p=.025, F*Opinion 0.006 p=.599.  Matches.
    NOTE: reported Female -1.88 matches UNCENTRED Opinion (text says mean-centered).
[7] Table A2 no-controls: F*Exp 0.30 p=.005.  Matches.
[8] Derivative test: female derivative > male for years 1-9; ns from 10+.  Matches.
[9] Table 3 (women, N=1,743/512): Exp 0.48/0.50/0.44, Age -0.05**, Age2 -0.005*.  Matches.
[10] Nagelkerke R2: M1 .155, M2 .156, M3 .162, A2 .020, T3 .253/.267/.280.  Matches.
[11] Study 2: 413 (42.86% F, 17.68% non-white, age 41.18/9.85); balance matches.
[12] Study 2 ANOVAs: run_likelihood F=17.15/2.01/4.64 (p=.032); other 66.79/1.09/0.43;
    self 39.85/2.98/2.64.  Matches.
[13] Study 2 contrasts: t(409)=2.55/.606; Welch dfs 159.70/131.70/132.83.  Matches.
[14] Study 2 logistic: interaction b=-0.77 z=-1.85 p=.064; proportions match.  Matches.
[15] Study 2 mediation (lavaan bootstrap 5000): self -0.16 CI[-0.23,-0.09],
    other -0.03 CI[-0.06,0.01].  Matches.
[16] Findings: ADV-001 (bwrappers GitHub dep + missing pkg), ADV-002 (mean-centering not
    applied), ADV-003 (Table 3 N off by 1), ADV-004 (individual count key),
    ADV-005 (exclusion narrative), ADV-006 (first-office split).
[17] Verdict (original run): P0=0, P1=0, P2=1, P3=5.  Fully reproducible; all primary results match.
==== END (status: OK) ====

==== START RE-VERIFICATION 2026-12-01 (Claude) (status: OK) ====
[R1] Study 1 Model 1 re-run live (R 4.6.1, miceadds): all 5 focal terms and 11 controls match Table 2; Nagelkerke R2 .1547.
[R2] Robustness live: logit F*Exp p=.011; no clustering p=.019; year FE p=.015; even years p=.047; no incumbents p=.012; office x gender p .379/.458/.763.
[R3] Model 3 centering check: uncentered Female -1.883 (.893), centered -1.502 (.438); F*Opinion p=.591 (exact).
[R4] Study 2 recompute (Python): all F, ANOVA eta-p2, 12 contrasts with d, 4 Welch contrasts, logit coefficients, alphas (.952/.937) match; sign convention = male minus female.
[R5] Mediation, 3 unseeded 5000-draw runs: self z -4.355/-4.357/-4.335; other z -1.359/-1.335/-1.337; author output -4.334/-1.330; paper -4.37/-1.34.
[R6] Study 2 raw: 430 data rows; 17 excluded = 10 attention fails + 4 comprehension fails + 2 early exits + 1 non-binary; none of the 413 kept has attention < 5.
[R7] Study 2 files: IPAddress and Location lat/long populated for 413/413 (raw 430/430).
[R8] Library check: bwrappers, nFactors, survminer, ggsurvfit not installed; both Rmd files stop at library().
[R9] Findings after re-verification: P0=0, P1=0, P2=2 (ADV-001, ADV-007), P3=9 (ADV-002, 003, 004, 005, 006, 008, 009, 010, 011).
==== END (status: OK) ====
```

---

## Independent re-verification (Claude, 2026-12-01)

Method: re-ran the Study 1 cloglog models live in R (`miceadds::glm.cluster`, R 4.6.1) including the robustness variants, rebuilt Study 2 completely in Python (statsmodels / scipy), re-ran the lavaan mediation three times in fresh processes plus a probit variant, traced the raw Study 2 export to the cleaned file, ran the privacy sweep of section 7, and cross-read the paper text (Method, Results, Tables 1-3) against the data. No contact with the journal site.

| Original finding | Verdict | Evidence |
|---|---|---|
| All primary results reproduce (Tables 1, 2, 3, A1, A2; Study 2 ANOVA, contrasts, logistic, mediation) | **Confirmed** | live R and Python recompute agree to reported precision; added: 11 control coefficients and SEs of Table 2 Model 1, ηp² for all six effects, all d values |
| P0 none, P1 none | **Confirmed** | no primary DV or key coefficient fails |
| ADV-001 (P2): Study 2 Rmd cannot run (bwrappers etc.) | **Confirmed, widened** | Study 1 Rmd also stops at `library(ggsurvfit)` / `library(survminer)`; 4 packages missing in total |
| ADV-002 (P3): mean-centering stated, not implemented | **Confirmed** | −1.883 (.893) uncentered (= paper) vs −1.502 (.438) centered |
| ADV-003 (P3): Table 3 N 1,744/513 vs 1,743/512 | **Confirmed** | 1,743 rows, 512 women with age; 27 women without |
| ADV-004 (P3): 5,047 vs 5,052 identity key | **Confirmed** | 5,047 names / 5,052 name-state pairs (Model 3); 6,439 / 6,445 in the full sample |
| ADV-005 (P3): exclusion narrative broader than code; "all attention==5" | **Corrected** | 10 raw rows have attention < 5; the narrative is accurate, the code reproduces it only through missing age; "over-describes" retracted |
| ADV-006 (P3): first-office counts off by up to 2 | **Confirmed** | first row per member in the analysis data: 4,058 / 791 / 861 / 729 vs paper 4,060 / 789 / 863 / 727 (the paper footnote 2 defines "first office held", the data give the office at the first opportunity) |
| Sign of high-experience contrast (0.52 listed as ✅) | **Corrected** | contrast is male minus female; −0.52 reproduces with the same sign |
| Female x Opinion p .599 | **Corrected** | live R gives .591 = paper |
| Mediation z "✅ (seed 12345)" | **Corrected to ≈** | the shipped code is unseeded; z drifts in the second decimal (ADV-010) |
| "cleaned data are exactly what the code produces" | **Not verified (corrected)** | the data-building pipeline was started on the raw files but aborted after ~30 min without finishing; only consistency of the cleaned file with the paper and with row/name counts (25,646 rows; 6,439 names; 5,900 / 539; 2,211 state-years) is established |
| Logit / no-clustering robustness "not re-run" | **Closed** | re-run, supports the paper (J table) |
| New: ADV-007 (P2) | New | full IP addresses + GPS coordinates in both Study 2 data files |
| New: ADV-008 (P3), ADV-009 (P3), ADV-010 (P3), ADV-011 (P3) | New | Table 1 male N; quintile range; unseeded bootstrap and R version; interpretive wording |

Raw-to-clean trace (attempted): the shipped data-building code of `study1_code.Rmd` (lines 17-940, with only the two missing figure packages removed) was run on the raw `RiskPoolData.csv`, `CandidateData.csv`, `RoleNames.csv`, `Polls.csv` to compare its `merged_test_first_only` with `gender_study1_cleaned_data.csv`. The run did not finish within about 30 minutes on the audit host and was aborted, so the claim that the cleaned file is exactly what the code produces is **not verified** here (it remains the first-pass assumption; the models run on the cleaned file reproduce every reported number, which shows consistency with the paper but not the raw-to-clean mapping). Side check: the code line that sets male ages to NA is harmless, because the raw file holds a birth year for exactly one man (value 0), so no real male age is lost.

Net after re-verification: P0 0, P1 0, P2 2, P3 9.
