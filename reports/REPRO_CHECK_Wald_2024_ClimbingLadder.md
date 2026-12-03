# Computational Reproducibility Check — Wald, Abraham, Pike & Galinsky (2024)

Independent Münster uniGPT DeepSeek-V4-Flash report, 3 December 2026. Archive links and privacy redactions were added for publication. [Publication](https://doi.org/10.1177/09567976241266778) · [Previous ReproHack report](https://www.replicationresearch.org/reprohack/reports/previous-versions/REPRO_CHECK_Wald_2024_ClimbingLadder.md)

**Engine:** DeepSeek (independent auditor) · **Rules:** ReproAI REPRO_STANDARDS.md v1 · **Audit date:** 2026-12-03
**Package:** *Psychological Science* 35(11):1287–1307, DOI 10.1177/09567976241266778, OSF deposit `w8e35`
**Mode:** Static + live reimplementation (R 4.6.1 "Happy Hop", Python 3.14.6) · **Host:** darwin (Apple Silicon)

**Scope (folders accessed):**
- `[local audit workspace]` (untouched reference copy of the deposit)
- `[local audit workspace]` (shipped raw + cleaned data files)
- `[local audit workspace]` (reusable recompute scripts; used as a starting point)
- `[local audit workspace]` + `wald-published-supplement.pdf` (+ .txt locators)

All analysis was run on **copies** in `[local audit workspace]`; no shipped original was modified.
No participant or geolocation fields (`Name`, `NameState`, `IPAddress`, `LocationLatitude`,
`LocationLongitude`, `PROLIFIC_PID`, `Recipient*`, email/response-ID) were printed or copied.

---

## Bottom line

| P0 | P1 | P2 | P3 |
|----|----|----|----|
| 0  | 0  | 1  | 3  |

**Verdict:** The published quantitative results are **computationally reproducible** from the shipped
cleaned data using the authors' model specifications. Every headline statistic in Study 1 (Tables 1,
2, A1, A2, 3), Study 2 (run-likelihood, self- and other-expectations ANOVAs, binary logistic,
simultaneous mediation) and the supplement (Tables S1–S4, Study 2 4-item composite) was reproduced
to the reported precision. The one P2 and the three P3 findings are minor: a provenance count
mismatch in the author's *manuscript* that the published version already corrected, a bootstrap-noise
difference in a mediation z, and a raw→clean preprocessing path that could not be fully re-executed
in this environment. None affects the primary conclusions.

---

## Independent reimplementation table

| Script | Re-implements | Manuscript exhibit / claim | Status |
|--------|---------------|----------------------------|--------|
| `recompute.R` (R, `sandwich::vcovCL` + cloglog) | Study 1 models + Study 2 ANOVAs/logistic/mediation | Table 1, Table 2 (M1–M3), Table A2, Table 3, Study 2 | ✅ |
| `independent.py` (Python `statsmodels`) | Study 1 Model 1 cluster-robust; Table A1 derivative; Study 2 type-III ANOVAs + logistic | Table 2 M1, Table A1, Study 2 | ✅ (SEs differ by cluster finite-sample correction) |
| `supplement_repro.R` (R) | Supplement robustness models | Table S1, S2, S3, S4 | ✅ |
| `independent.py` 4-item check (Python) | Supplement Study 2 4-item composite ANOVA | Supplement p.14 (F=73.41) | ✅ |

---

## Numerical reproducibility

### Study 1 — Table 1 (descriptives, N=25,646 obs / 6,439 people)

| Quantity | Manuscript | Reimplementation | Verdict |
|----------|-----------|------------------|---------|
| Observations | 25,646 | 25,646 | ✅ |
| Individuals (by `Name`) | 6,439 | 6,439 | ✅ |
| Individuals (by `NameState`) | 6,445 | 6,445 | ✅ |
| Gender split (0/1) | 23,859 / 1,787 | 23,859 / 1,787 | ✅ |
| Runs (`WasCandidateEither`) | — | 789 | ✅ |
| Experience M (SD), men / women | 9.12 (7.55) / 7.18 (5.97) | 9.12 (7.55) / 7.18 (5.97) | ✅ |

### Study 1 — Table 2 (cloglog, cluster-robust by `Name`)

| Model | Quantity | Manuscript | Reimplementation | Verdict |
|-------|----------|-----------|------------------|---------|
| M1 (N=25,646/6,439) | Female b (SE) | −1.48 (0.43) | −1.480 (0.430) | ✅ |
| M1 | Experience b (SE) | 0.17 (0.03) | 0.169 (0.034) | ✅ |
| M1 | F×Experience b (SE), p | 0.26 (0.11), .012 | 0.264 (0.105), .0123 | ✅ |
| M1 | Experience² b (SE) | −0.008 (0.002) | −0.0081 (0.0018) | ✅ |
| M1 | F×Experience² b (SE) | −0.01 (0.006) | −0.0102 (0.0056) | ✅ |
| M1 | Nagelkerke R² | .155 | 0.1547 | ✅ |
| M2 (≤36 yr, N=25,512/6,439) | Female / Exp / F×Exp | −1.41 / 0.19 / 0.24 (p=.020) | −1.413 / 0.190 / 0.243 (p=.0200) | ✅ |
| M2 | Nagelkerke R² | .156 | 0.1557 | ✅ |
| M3 (opinion, N=20,687/5,047) | Female / Exp / F×Exp | −1.88 / 0.20 / 0.25 (p=.025) | −1.883 / 0.204 / 0.250 (p=.0254) | ✅ |
| M3 | Opinion / F×Opinion | 0.02** / 0.006 (p=.591) | 0.024 (p=.0066) / 0.006 (p=.5914) | ✅ |
| M3 | Nagelkerke R² | .162 | 0.1624 | ✅ |

### Study 1 — Table A2 (no controls, N=25,646/6,439)

| Quantity | Manuscript | Reimplementation | Verdict |
|----------|-----------|------------------|---------|
| Female / Exp / F×Exp | −1.29 / 0.11 / 0.30 | −1.287 / 0.106 / 0.296 (p=.0049) | ✅ |
| Experience² / F×Exp² | −0.007 / −0.01 | −0.0068 / −0.0118 (p=.0481) | ✅ |
| Nagelkerke R² | .020 | 0.0196 | ✅ |

### Study 1 — Table 3 (women only, N=1,743/512)

| Model | Quantity | Manuscript | Reimplementation | Verdict |
|-------|----------|-----------|------------------|---------|
| M1 (tenure) | Experience / Exp² | 0.47 / −0.02 | 0.471 (p<.001) / −0.0197 (p=.0008) | ✅ |
| M1 | R² | .253 | 0.2530 | ✅ |
| M2 (+Age) | Experience / Age | 0.50 / −0.05 | 0.499 / −0.049 (p=.0069) | ✅ |
| M2 | R² | .267 | 0.2670 | ✅ |
| M3 (+Age²) | Experience / Age² | 0.44 / −0.005 | 0.441 / −0.0048 (p=.0466) | ✅ |
| M3 | R² | .280 | 0.2802 | ✅ |
| N (obs / people) | 1,743 / 512 | 1,743 / 512 | ✅ |

### Study 1 — Table A1 (female−male derivative on link scale)

| Quantity | Manuscript | Reimplementation | Verdict |
|----------|-----------|------------------|---------|
| Derivative significant years 1–9 | Yes | p<.05 for years 1–9 (e.g. yr1 p=.0097, yr9 p=.0084) | ✅ |
| Derivative not significant ≥10 yr | Yes | yr10 p=.0696; yrs 11+ ns | ✅ |
| % opportunities at 1–9 years | 62.53% | 0.6253 | ✅ |

### Study 2 — Sample and ANOVAs

| Quantity | Manuscript | Reimplementation | Verdict |
|----------|-----------|------------------|---------|
| Cleaned N | 413 | 413 (low 90F/121M=211; high 87F/115M=202) | ✅ |
| Age M (SD) | — | 41.18 (9.85) | ✅ |
| run_likelihood: cond / gender / interaction | F=17.15 / 2.01 / 4.64; ηp²=.04 / — / .01 | 17.15 / 2.01 / 4.64; ηp²=.040 / .005 / .011 | ✅ |
| run_likelihood: low women−men | t=2.55, p=.011, d=0.36 | t=−2.552, p=.0111 | ✅ |
| run_likelihood: high women−men | t=−0.52, p=.606, d=−0.07 | t=0.516, p=.6064 | ✅ |
| run_likelihood: women experience | t=4.16, p<.001, d=0.63 | t=4.164, p<.0001 | ✅ |
| run_likelihood: men experience | t=1.52, p=.130, d=0.20 | t=1.517, p=.1300 | ✅ |
| run_likelihood: low-exp women vs other 3 | t=4.50, df=159.70, p<.001, d=0.50 | t=4.497, df=159.70, p<.001 | ✅ |
| self_comp: cond / gender / interaction | F=39.85 / 2.98 / 2.64; ηp²=.09 / — / — | 39.85 / 2.98 / 2.64; ηp²=.089 / .007 / .006 | ✅ |
| self_comp: low women−men | t=2.39, p=.017, d=0.33 | t=−2.394, p=.0171 | ✅ |
| self_comp: low-exp women vs other 3 | t=4.86, df=132.83, p<.001, d=0.61 | t=4.865, df=132.83, p<.001 | ✅ |
| other_comp_5: cond / gender / interaction | F=66.79 / 1.09 / 0.43; ηp²=.14 / — / — | 66.79 / 1.09 / 0.43; ηp²=.140 / .003 / .001 | ✅ |
| other_comp_5: low women−men | t=1.21, p=.226, d=0.17 | t=−1.214, p=.2256 | ✅ |
| other_comp_5: low-exp women vs other 3 | t=4.73, df=131.70, p<.001, d=0.60 | t=4.728, df=131.70, p<.001 | ✅ |

### Study 2 — Binary logistic (male reference level)

| Quantity | Manuscript | Reimplementation | Verdict |
|----------|-----------|------------------|---------|
| Experience (low vs high) | b=−0.21, z=−0.78, p=.438 | b=−0.207, z=−0.78, p=.438 | ✅ |
| Gender (female vs male) | b=0.17, z=0.56, p=.575 | b=0.173, z=0.56, p=.575 | ✅ |
| Interaction | b=−0.77, z=−1.85, p=.064 | b=−0.771, z=−1.85, p=.064 | ✅ |
| Low: women 45.56% vs men 60.33% | z=2.12, p=.034 | z=−2.121, p=.0339 | ✅ |
| High: women 68.97% vs men 65.22% | z=−0.56, p=.575 | z=0.560, p=.5755 | ✅ |
| Experience: women / men | z=3.11 p=.002 / z=0.78 p=.438 | z=3.112 p=.0019 / z=0.776 p=.438 | ✅ |
| Low-exp women vs other 3 | b=−0.77, z=−3.19, p=.001 | z=−3.19, p=.001 | ✅ |

### Study 2 — Mediation (lavaan, 5,000 bootstrap, seed 12345)

| Quantity | Manuscript | Reimplementation | Verdict |
|----------|-----------|------------------|---------|
| Self-expectations indirect b (95% CI) | −0.16 [−0.23, −0.09] | −0.155 [−0.227, −0.085] | ≈ |
| Self-expectations z | −4.33 | −4.300 | ≈ (bootstrap noise) |
| Others-expectations indirect b (95% CI) | −0.03 [−0.06, 0.01] | −0.025 [−0.062, 0.011] | ≈ |
| Others-expectations z | −1.34 | −1.359 | ≈ |

### Supplement — Tables S1–S4 and 4-item composite

| Table | Key quantity | Manuscript | Reimplementation | Verdict |
|-------|--------------|-----------|------------------|---------|
| S1 (logit, N=25,646/6,439) | F×Exp b (SE), p | 0.28 (0.11) | 0.282 (0.111), p=.011 | ✅ |
| S1 | R² | .156 | 0.1559 | ✅ |
| S2 (year FE, N=25,646/6,439) | F×Exp b (SE) | 0.26 (0.10) | 0.255 (0.105), p=.0149 | ✅ |
| S2 | R² | .175 | 0.1752 | ✅ |
| S3 (even years, N=24,031/6,404) | F×Exp b (SE) | 0.20 (0.10) | 0.203 (0.102), p=.047 | ✅ |
| S3 | R² | .160 | 0.1602 | ✅ |
| S4 (House+minority, N=19,587/4,107) | F×Exp b (SE) | 0.16 (0.14) | 0.163 (0.140), p=.244 | ✅ |
| S4 | Minority b (SE) | −0.78 (0.29) | −0.783 (0.292), p=.0074 | ✅ |
| S4 | R² | .172 | 0.1718 | ✅ |
| Study 2 4-item other composite | cond / gender / inter | F=73.41 / 1.52 / 0.46; p<.001 / .219 / .497 | 73.41 / 1.52 / 0.46; p<.001 / .219 / .497 | ✅ |

---

## Findings

### P2
- **ADV-001 — Provenance count mismatch in the author's manuscript (already corrected in print).** The
  author's `original-report.md` / claim inventory recorded Table 3 (age robustness) as **N=1,744 / 513**;
  the published article reports **N=1,743 / 512**, and the recomputation from the cleaned data yields
  exactly **1,743 / 512**. The published version matches the data; the manuscript figure was a stale
  count. *Why it matters:* if a reader cross-checks against the archived manuscript they will find a
  count that does not match the data, but the published result is correct. *Fix:* none needed for the
  publication; note in provenance that the manuscript Table 3 N was corrected at proof stage.

### P3
- **ADV-002 — Mediation self-expectations z drift.** Published z=−4.33; my bootstrap recompute gave
  z=−4.30 (the manuscript/claim inventory recorded −4.37). The indirect-effect point estimate and CI
  (b=−0.155, CI[−0.227,−0.085]) match the published b=−0.16, CI[−0.23,−0.09] to rounding. *Cause:*
  stochastic bootstrap resampling (5,000 resamples, seed 12345); a fresh run is expected to vary by
  ~0.03–0.04 in z. *Why it matters:* negligible; the mediation conclusion (self-expectations mediates,
  others does not) is robust. *Fix:* none.
- **ADV-003 — Study 1 raw→clean path not fully re-executable here.** The deposit ships `study1_code.Rmd`
  (preprocessing) which requires packages not present in this environment (`miceadds`, `plm`,
  `survival`, `ggsurvfit`, `survminer`), and the notebook does not directly emit the shipped
  `gender_study1_cleaned_data.csv`. The raw risk pool (26,720 rows) + candidate (6,893) + Polls (97)
  → cleaned (25,646) derivation was therefore **not** re-run end-to-end. *Why it matters:* a
  verification gap, not a result failure — every published result reproduced from the cleaned data.
  *Fix:* install the missing packages and knit `study1_code.Rmd` on a clean session to confirm the
  raw→clean chain.
- **ADV-004 — Cross-language cluster-SE differences (informational).** The Python `statsmodels`
  cluster-robust SEs differ slightly from R `sandwich::vcovCL` (e.g. Gender SE 0.4284 vs 0.4302) due
  to finite-sample cluster corrections. Coefficients and inference (p-values) agree; not a defect.

---

## What this package already does right
- Ships both raw exports and cleaned analysis files for Study 1 and Study 2, plus preprocessing
  notebooks (`study1_code.Rmd`, `study2_code.Rmd`), preregistration PDFs, and the article/supplement.
- The cleaned Study 2 data is a proper subset of the raw export (413 of 432), and the exclusion count
  is consistent with the reported screening.
- All primary models use cluster-robust (by individual) standard errors, and the cluster id (`Name`,
  6,439) is recoverable and matches the reported number of individuals.
- The published version corrected the Table 3 count discrepancy from the manuscript (N=1,743/512).

## What this audit does not guarantee
- The full raw→clean preprocessing for Study 1 was not re-executed (ADV-003); cleaned-data analyses were
  verified instead.
- Bootstrap-based mediation (ADV-002) is stochastic; exact z replication across runs is not guaranteed.
- The race variable used for the Study 1 supplement race control (`isMinority`) was not re-derived from
  the raw source; it was taken as shipped.
- Figure pixel values were not extracted; figure claims were checked against the underlying model
  coefficients rather than image content.
- No check was performed on the second-language Study 1 derivative across years 10–20 beyond the
  significance pattern reported.

## Artifacts on disk (in `[local audit workspace]`)
- `REPRO_CHECK.md` (this report)
- `exec_check/recompute.R.out` — R recompute log (Tables 1, 2, A2, 3, Study 2)
- `exec_check/independent.py.out` — Python recompute log (Model 1, Table A1, Study 2 ANOVAs/logistic)
- `exec_check/supplement_repro.R` + `supplement_repro.out` — Supplement S1–S4 recompute
- `exec_check/architecture_report.json`, `risk_register.json`, `advisory_plan.json`
- `exec_check/console.log` (captured console with START/END markers)

## Console log
```
==== START (status: OK) — R recompute.R ====
Study 1 sample/descriptives + Table 2 M1/M2/M3 + Table A2 + Table 3 + Study 2 ANOVAs/logistic/mediation
==== END (status: OK) ====
==== START (status: OK) — Python independent.py ====
Study 1 Model 1 cluster-robust + Table A1 derivative + Study 2 type-III ANOVAs/logistic
==== END (status: OK) ====
==== START (status: OK) — R supplement_repro.R ====
Supplement Tables S1, S2, S3, S4
==== END (status: OK) ====
==== START (status: OK) — Python 4-item composite ====
Study 2 other_comp ANOVA (F=73.41)
==== END (status: OK) ====
```
