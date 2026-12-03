# Computational Reproducibility Check — Wald, Abraham, Pike & Galinsky (2024)

**Publication-package audit, 3 December 2026.** An independent DeepSeek V4 Flash agent ran the package check through the University of Münster’s uniGPT endpoint in OpenCode. It followed ReproAI Step 3 and used R 4.6.1 and Python 3.14.6 on macOS. The scope was the final article, Sage supplement and copies of the OSF deposit. [Article](https://doi.org/10.1177/09567976241266778) · [Supplement](https://journals.sagepub.com/doi/suppl/10.1177/09567976241266778) · [OSF deposit](https://osf.io/w8e35/) · [Runbook and standards](https://github.com/replicationresearch/initialcheck/tree/52d7e4d5981cb95a33e068d84574db38ad9b5e29)

[Previous ReproHack report](previous-versions/REPRO_CHECK_Wald_2024_ClimbingLadder.md)

## Bottom line

| Severity | Count | Findings |
| --- | ---: | --- |
| P0 blocker | 0 | |
| P1 high | 0 | |
| P2 medium | 0 | |
| P3 low | 1 | ADV-003 |

**Verdict.** DeepSeek reproduced the headline estimates for both studies from the deposited cleaned data. Selected robustness checks also reproduced, including the four field models and four-item composite in the final supplement. The final publication gives the same row and participant counts as the deposited data for the women-only age models. The Study 1 archival preprocessing path remained unverified in this run.

## Independent reimplementation table

| Script | Re-implements | Manuscript exhibit / claim | Status |
|--------|---------------|----------------------------|--------|
| `recompute.R` (R, `sandwich::vcovCL` + cloglog) | Study 1 models + Study 2 ANOVAs/logistic/mediation | Table 1, Table 2 (M1–M3), Table A2, Table 3, Study 2 | ✅ |
| `independent.py` (Python `statsmodels`) | Study 1 Model 1 cluster-robust; Table A1 derivative; Study 2 type-III ANOVAs + logistic | Table 2 M1, Table A1, Study 2 | ✅ (SEs differ by cluster finite-sample correction) |
| `supplement_repro.R` (R) | Supplement robustness models | Table S1, S2, S3, S4 | ✅ |
| `independent.py` 4-item check (Python) | Supplement Study 2 4-item composite ANOVA | Supplement p. 15 (F = 73.41) | ✅ |

---

## Numerical reproducibility

### Study 1 — Table 1, p. 1292

| Quantity | Published target | Reimplementation | Verdict |
|----------|-----------|------------------|---------|
| Observations | 25,646 | 25,646 | ✅ |
| Individuals (by `Name`) | 6,439 | 6,439 | ✅ |
| Individuals by name and state | — | 6,445 | Alternative key |
| Gender split (0/1) | 23,859 / 1,787 | 23,859 / 1,787 | ✅ |
| Runs (`WasCandidateEither`) | — | 789 | Data check |
| Experience M (SD), men / women | 9.12 (7.55) / 7.18 (5.97) | 9.12 (7.55) / 7.18 (5.97) | ✅ |

### Study 1 — Table 2, p. 1294

| Model | Quantity | Published target | Reimplementation | Verdict |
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

| Quantity | Published target | Reimplementation | Verdict |
|----------|-----------|------------------|---------|
| Female / Exp / F×Exp | −1.29 / 0.11 / 0.30 | −1.287 / 0.106 / 0.296 (p=.0049) | ✅ |
| Experience² / F×Exp² | −0.007 / −0.01 | −0.0068 / −0.0118 (p=.0481) | ✅ |
| Nagelkerke R² | .020 | 0.0196 | ✅ |

### Study 1 — Table 3, p. 1297

| Model | Quantity | Published target | Reimplementation | Verdict |
|-------|----------|-----------|------------------|---------|
| M1 (tenure) | Experience / Exp² | 0.47 / −0.02 | 0.471 (p<.001) / −0.0197 (p=.0008) | ✅ |
| M1 | R² | .253 | 0.2530 | ✅ |
| M2 (+Age) | Experience / Age | 0.50 / −0.05 | 0.499 / −0.049 (p=.0069) | ✅ |
| M2 | R² | .267 | 0.2670 | ✅ |
| M3 (+Age²) | Experience / Age² | 0.44 / −0.005 | 0.441 / −0.0048 (p=.0466) | ✅ |
| M3 | R² | .280 | 0.2802 | ✅ |
| N (obs / people) | 1,743 / 512 | 1,743 / 512 | ✅ |

### Study 1 — Table A1, female−male derivative on the link scale

| Quantity | Published target | Reimplementation | Verdict |
|----------|-----------|------------------|---------|
| Derivative significant years 1–9 | Yes | p<.05 for years 1–9 (e.g. yr1 p=.0097, yr9 p=.0084) | ✅ |
| Derivative not significant ≥10 yr | Yes | yr10 p=.0696; yrs 11+ ns | ✅ |
| % opportunities at 1–9 years | 62.53% | 0.6253 | ✅ |

### Study 2 — Sample and ANOVAs, pp. 1300–1301

| Quantity | Published target | Reimplementation | Verdict |
|----------|-----------|------------------|---------|
| Cleaned N | 413 | 413 (low 90F/121M=211; high 87F/115M=202) | ✅ |
| Age M (SD) | — | 41.18 (9.85) | ✅ |
| run_likelihood: cond / gender / interaction | F=17.15 / 2.01 / 4.64; ηp²=.04 / — / .01 | 17.15 / 2.01 / 4.64; ηp²=.040 / .005 / .011 | ✅ |
| Run likelihood, low-experience gender contrast | t=2.55, p=.011, d=0.36 | t=−2.552, p=.0111 | ✅ |
| Run likelihood, high-experience gender contrast | t=−0.52, p=.606, d=−0.07 | t=0.516, p=.6064 | ✅ |
| run_likelihood: women experience | t=4.16, p<.001, d=0.63 | t=4.164, p<.0001 | ✅ |
| run_likelihood: men experience | t=1.52, p=.130, d=0.20 | t=1.517, p=.1300 | ✅ |
| run_likelihood: low-exp women vs other 3 | t=4.50, df=159.70, p<.001, d=0.50 | t=4.497, df=159.70, p<.001 | ✅ |
| self_comp: cond / gender / interaction | F=39.85 / 2.98 / 2.64; ηp²=.09 / — / — | 39.85 / 2.98 / 2.64; ηp²=.089 / .007 / .006 | ✅ |
| Self-expectations, low-experience gender contrast | t=2.39, p=.017, d=0.33 | t=−2.394, p=.0171 | ✅ |
| self_comp: low-exp women vs other 3 | t=4.86, df=132.83, p<.001, d=0.61 | t=4.865, df=132.83, p<.001 | ✅ |
| other_comp_5: cond / gender / interaction | F=66.79 / 1.09 / 0.43; ηp²=.14 / — / — | 66.79 / 1.09 / 0.43; ηp²=.140 / .003 / .001 | ✅ |
| Other-expectations, low-experience gender contrast | t=1.21, p=.226, d=0.17 | t=−1.214, p=.2256 | ✅ |
| other_comp_5: low-exp women vs other 3 | t=4.73, df=131.70, p<.001, d=0.60 | t=4.728, df=131.70, p<.001 | ✅ |

The published and recomputed signs in some simple gender contrasts reflect the choice of reference group. The group means and two-sided tests agree.

### Study 2 — Binary logistic (male reference level)

| Quantity | Published target | Reimplementation | Verdict |
|----------|-----------|------------------|---------|
| Experience (low vs high) | b=−0.21, z=−0.78, p=.438 | b=−0.207, z=−0.78, p=.438 | ✅ |
| Gender (female vs male) | b=0.17, z=0.56, p=.575 | b=0.173, z=0.56, p=.575 | ✅ |
| Interaction | b=−0.77, z=−1.85, p=.064 | b≈−0.767, z=−1.85, p=.064 | ✅ |
| Low: women 45.56% vs men 60.33% | z=2.12, p=.034 | z=−2.121, p=.0339 | ✅ |
| High: women 68.97% vs men 65.22% | z=−0.56, p=.575 | z=0.560, p=.5755 | ✅ |
| Experience: women / men | z=3.11 p=.002 / z=0.78 p=.438 | z=3.112 p=.0019 / z=0.776 p=.438 | ✅ |
| Low-exp women vs other 3 | b=−0.77, z=−3.19, p=.001 | z=−3.19, p=.001 | ✅ |

### Study 2 — Mediation (lavaan, 5,000 bootstrap, seed 12345)

| Quantity | Published target | Reimplementation | Verdict |
|----------|-----------|------------------|---------|
| Self-expectations indirect b (95% CI) | −0.16 [−0.23, −0.09] | −0.155 [−0.227, −0.085] | ≈ |
| Self-expectations z | −4.33 | −4.300 | ≈ (bootstrap noise) |
| Others-expectations indirect b (95% CI) | −0.03 [−0.06, 0.01] | −0.025 [−0.062, 0.011] | ≈ |
| Others-expectations z | −1.34 | −1.359 | ≈ |

### Supplement — Tables S1–S4 and 4-item composite

| Table | Key quantity | Published target | Reimplementation | Verdict |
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

## Findings and publication changes

- **ADV-003 · P3.** Study 1’s notebook requires additional packages that were unavailable in the audit environment. The audit used the deposited cleaned data for the field models. A pinned environment and an explicit export of the cleaned data would make the preprocessing easier to verify.
- **Resolved publication difference.** The earlier manuscript gave 1,744 rows and 513 people in the Table 3 age analysis. The version of record and the deposited data give 1,743 and 512. The 23,859 male opportunities in the final Table 1 also agree with the deposit.
- **Implementation variation.** The self-expectations mediation *z* is −4.30, compared with −4.33 reported. The estimated indirect effect and interval agree at the reported precision. R and Python use different finite-sample corrections for the clustered standard errors. Model coefficients and the associated inferences agree.

The cleaned Study 2 dataset contains 413 of the 432 parsed survey records. DeepSeek verified the subset relationship and refit the principal models on the analysis sample.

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
