# Reproducibility check — Majeed et al. (2021)

**Publication-package audit, 3 December 2026.** An independent DeepSeek V4 Flash agent ran the package check through the University of Münster’s uniGPT endpoint in OpenCode. It followed ReproAI Step 3 and checked the final APA article, the random-effects supplement and the Figshare analysis package. [Article](https://doi.org/10.1037/pmu0000283) · [Data, code and Table S1](https://doi.org/10.25440/smu.21252285) · [Runbook and standards](https://github.com/replicationresearch/initialcheck/tree/52d7e4d5981cb95a33e068d84574db38ad9b5e29)

[Previous ReproHack report](previous-versions/REPRO_CHECK_Majeed_2021_BedtimeMusic_Sleep.md)

## Bottom line

The R and Python refits recover the principal frequentist results. The sad-music sleep confidence interval has a sign error in the published prose, while the correctly signed Table 4 interval agrees with the refit. The exploratory mediation table reproduces with the authors’ version of mlma, and the bootstrap results change substantially under a later version.

| Severity | Count | Findings |
| --- | ---: | --- |
| P0 blocker | 0 | |
| P1 high | 0 | |
| P2 medium | 2 | F1, F2 |
| P3 low | 0 | |

## Execution

The Figshare archive and the separately verified Table S1 match the archived checksums. The calculations used the cleaned diary data with 874 observations from 62 participants. R 4.6.1 refit the maximum-likelihood mixed models using lme4, lmerTest and effectsize. Python 3.14.6 with statsmodels independently refit the principal models. The author script uses RStudio to resolve its working directory. DeepSeek ran reimplementations on copies of the deposit.

## 2. Reproduction results (by published locator)

**Table 1 — Sample characteristics (N = 62):** All 9 rows reproduce exactly in R and Python.
Age 21.84 (2.31); sex 75.81% F; ethnicity 79.03% Chinese; income 4.24 (2.43); SES 5.95 (1.19);
sleep-med 1.61%; caffeine 59.68%; music lessons 4.02 (4.50); music practice 3.53 (4.53).

**Table 3 — Condition means (N = 62/cell):** All 15 cells reproduce exactly (per-participant
average, then across):
| Outcome | Happy | Sad | Pink |
|---|---|---|---|
| Sleep quality | 3.65 (2.07) | 3.51 (2.11) | 4.26 (2.26) |
| Stress | 4.56 (2.48) | 4.59 (2.62) | 4.94 (2.56) |
| Neg affect | 1.43 (0.49) | 1.49 (0.59) | 1.57 (0.63) |
| Pos affect | 2.40 (0.80) | 2.36 (0.84) | 2.14 (0.78) |
| Life satisfaction | 3.42 (0.71) | 3.37 (0.72) | 3.26 (0.76) |

**Table 4 (p. 155) — Fixed effects.** All ten contrasts were refit. The estimates, intervals and inferences closely agree in R and Python. Columns γ, SE and *p* below show the paper’s display precision.
| Outcome | Cond | β (paper) | β (recompute) | γ (SE) | p |
|---|---|---|---|---|---|
| Sleep | H | -.10 [-.17,-.02] | -.097 [-.173,-.020] | -0.61 (0.24) | .013 |
| Sleep | S | -.12 [-.19,-.04] | -.116 [-.192,-.040] | -0.72 (0.24) | .003 |
| Stress | H | -.12 [-.19,-.04] | -.118 [-.195,-.042] | -0.40 (0.13) | .002 |
| Stress | S | -.10 [-.18,-.03] | -.102 [-.178,-.025] | -0.34 (0.13) | .009 |
| Neg affect | H | -.15 [-.23,-.08] | -.155 [-.231,-.079] | -0.14 (0.03) | <.001 |
| Neg affect | S | -.10 [-.17,-.02] | -.098 [-.174,-.022] | -0.09 (0.03) | .012 |
| Pos affect | H | .23 [.15,.30] | .230 [.155,.305] | 0.27 (0.04) | <.001 |
| Pos affect | S | .20 [.12,.27] | .200 [.125,.275] | 0.23 (0.04) | <.001 |
| Life sat | H | .17 [.10,.25] | .173 [.097,.249] | 0.17 (0.04) | <.001 |
| Life sat | S | .11 [.04,.19] | .115 [.039,.190] | 0.11 (0.04) | .003 |

**Happy-vs-sad contrasts:** all non-significant. Sleep p=.636; stress .657; neg affect .137;
pos affect .410; life satisfaction .125 (all ps ≥ .125).

**Hommel correction:** max adjusted p = .0117 ≤ .012 (paper's threshold).

**Table S1 — Random effects / ICC:** All 5 rows reproduce.
| Outcome | ICC | rand. int | residual |
|---|---|---|---|
| Sleep | .23 | 2.57 | 8.66 |
| Stress | .69 | 5.42 | 2.46 |
| Neg affect | .61 | 0.26 | 0.17 |
| Pos affect | .65 | 0.54 | 0.28 |
| Life satisfaction | .69 | 0.46 | 0.21 |

**Table 5 (p. 155) — Multilevel mediation through sleep.** All eight reported bootstrap means and confidence limits match the summary output from the authors’ mlma 6.1-1 implementation. See F2 for the version sensitivity.

**Sensitivity footnotes:** (5) Sleep-medication exclusion (chrMED != 1 → 61 people, 859 days)
reproduces the same pattern; (6) Musical-experience moderation — sleep quality not moderated
(Hx p=.215, Sx p=.433), but stress (Sx p=.009), neg affect (Sx p=.011), pos affect (Hx p=.013)
moderated, life satisfaction not (p=.810/.418). Matches the paper.

## Findings

### F1 · P2 — The sad-music confidence interval has a sign error in the prose

The prose on p. 153 reports β = −.12, CI [−.19, +.04], *p* = .003. Table 4 on p. 155 reports [−.19, −.04]. The refit gives β = −.116, CI [−.192, −.040] and *p* = .00297. Restore the minus sign in the prose.

### F2 · P2 — The exploratory mediation depends on the bootstrap implementation

The published values match the bootstrap means and confidence limits from mlma 6.1-1. For happy music and stress, the old summary gives a bootstrap mean of .0010 and an interval [−.0093, .0113], even though the fitted indirect estimate is −.0592. An independent product-of-coefficients calculation gives −.0590. With mlma 6.4.1 on the same input, the bootstrap mean is −.0594 with an interval [−.0808, −.0380]. All eight intervals exclude zero in that later implementation.

This is a numerical sensitivity of the exploratory mediation, independent of the primary treatment contrasts. The underlying package mechanism and the causal interpretation of the resulting estimates were outside the verified claims of this run. Report the package version and bootstrap convention when interpreting Table 5.

## Coverage limits

The happy-music sleep bridge-sampling ratio was 13.72 in the rerun and 13.12 in the article. The audited and published fits use different brms versions, and the bridge estimator is stochastic. The audit verified one numerical ratio. The other nine ratios and the sensitivity to prior choices remain outside this check. Item-level reliability, the original audio files and recruitment or procedural details could not be reconstructed from the deposited cleaned data.
