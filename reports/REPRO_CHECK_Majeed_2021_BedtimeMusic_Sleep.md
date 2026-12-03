# Reproducibility Check Report — Majeed, Lua, Chong, Lew & Hartanto (2021)

Independent Münster uniGPT DeepSeek-V4-Flash report, 3 December 2026. Archive links and privacy redactions were added for publication. [Publication](https://doi.org/10.1037/pmu0000283) · [Previous ReproHack report](https://www.replicationresearch.org/reprohack/reports/previous-versions/REPRO_CHECK_Majeed_2021_BedtimeMusic_Sleep.md)

**Paper:** *Does bedtime music listening improve subjective sleep quality and next-morning
well-being in young adults? A randomized cross-over trial.* Psychomusicology: Music, Mind, and
Brain, 31(3–4), 149–158. doi:10.1037/pmu0000283

**Audit:** Independent computational reproducibility check (fresh end-to-end run) of the published
package. Performed by the DeepSeek auditor (primary), as a cross-check of the parent
ReproAI/Claude report.

## 1. Method

- **Package source:** ResearchBox #293 / Figshare `music_sleep_data.zip` (SHA256
  `9f68baaf7c850ff1e0959437e90cabb080240dbb7c6894fde09b17250c8f56ac`). The ResearchBox
  `researchbox293.zip` is a broken/blocked download (HTTP 406 HTML error page); the Figshare
  archive was used, consistent with the parent report.
- **Data:** `musslp_cleaneddata.csv` (874 rows, 62 participants; 930 possible → 93.98%
  completion). Working copies verified by SHA256 (data
  `3618db305230cc11c9fd60d3975f844fd89feea9c11bd5c131cde7999db84b88`).
- **Primary model:** `lmer(outcome ~ conditionH + conditionS + (1 | participantID)`, REML=FALSE
  (ML), lme4; p-values via lmerTest Satterthwaite; pink noise = reference. Effect sizes (β) via
  `effectsize::standardize_parameters(method="pseudo")`; ICC/variance via `merTools::ICC()` +
  `VarCorr`; Hommel via `p.adjust(..., "hommel")`; mediation via `mlma::data.org`/`boot.mlma`
  (seed=0); BFs via `brms::bayes_factor` (bridge sampling).
- **Two independent engines:** (1) R 4.6.1 with lme4/lmerTest/effectsize/merTools/mlma/brms;
  (2) Python 3.14.6 with statsmodels `MixedLM` (ML) + pandas, plus a hand-derived
  Lorah-2018 pseudo-β formula.
- **Working copies:** all analyses run on copies in `[local audit workspace]`;
  the author's `Analytic Script.r` was read for specification but not executed headless (it
  requires RStudio; see Scope Gaps).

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

**Table 4 — Fixed effects (frequentist; N = 62, Nobs = 874):** All 10 rows of γ/SE/p/β/CI
reproduce to 3 decimals. Independent Python/statsmodels run agrees.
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

**Table 5 — Multilevel mediation (indirect effect through sleep):** All 8 reported values
reproduce exactly under the paper's `mlma` 6.1.1 (bootstrap mean + percentile CI). See Finding F2
for a substantive caveat.

**Sensitivity footnotes:** (5) Sleep-medication exclusion (chrMED != 1 → 61 people, 859 days)
reproduces the same pattern; (6) Musical-experience moderation — sleep quality not moderated
(Hx p=.215, Sx p=.433), but stress (Sx p=.009), neg affect (Sx p=.011), pos affect (Hx p=.013)
moderated, life satisfaction not (p=.810/.418). Matches the paper.

## 3. Findings

### F1 — ADV-001 persists in the PUBLISHED version (prose-vs-table CI contradiction)
- **Locator:** Published article, "sleep quality — sad music" prose vs Table 4 (and C50).
- **Published prose:** `β = −.12 [−.19, .04], p = .003` — CI upper bound **.04** (contains 0).
- **Published Table 4:** `[−0.19, −0.04]` — excludes 0.
- **Recompute:** β = −0.116, CI **[−0.192, −0.040]** — excludes 0, matching **Table 4**, not the prose.
- **Assessment:** The prose CI is a typo (upper bound should be −.04). The underlying effect is
  genuinely significant and the reported CI excludes 0. The parent report's ADV-001 therefore
  persists in the published article, but it is a presentation/typo issue, not a substantive one.

### F2 — mlma version materially changes the mediation result (Table 5)
- **Locator:** Table 5 (all 8 cells), C55–C59.
- The paper reports the **bootstrap mean** of the indirect effect (e.g. stress-happy = .0010)
  with a percentile bootstrap CI that includes 0 → "no mediation." These values **reproduce
  exactly** under the paper's `mlma` 6.1.1.
- **But** the model's **point estimate** (a×b, verified independently via lme4
  product-of-coefficients) is **−0.059** for stress-happy — ~60× larger in magnitude and
  **excludes 0**. Under the current `mlma` 6.4.1, the bootstrap mean ≈ the point estimate
  (−0.059) with CI [−0.081, −0.038], i.e. **significant mediation**.
- **Assessment:** The paper's "no mediation" conclusion rests entirely on `mlma` 6.1.1's
  bootstrap mean, which diverges ~60× from the point estimate and is a **version-specific
  artifact** — the same analysis under `mlma` 6.4.1 yields a significant indirect effect.
  This is more than the parent report's NOTE-001 ("legitimate reporting choice"); it is a real
  version-sensitivity/robustness concern. The paper itself labels mediation "preliminary," and
  no headline conclusion changes, but the mediation finding is not robust to the `mlma` version.

### F3 — Minor: Bayesian BF version drift
- **Locator:** Table 4 BF10 column (C39–C48).
- Spot-check (sleep-happy) recomputed BF10 = **13.72** vs published **13.12** (parent report got
  14.03). Within a few percent, attributable to brms/Stan version drift (paper brms 2.16.1 vs
  here 2.23.0) and the stochastic bridge-sampling estimator. Direction/interpretation unchanged
  ("strong evidence"). Full 10-BF set not re-run due to compute cost.

## 4. Scope gaps (not verifiable from the deposit)

- **Reliability α (C30, C32):** GSQS α = [.81, .89], PA α = [.94, .97], NA α = [.84, .94].
  The deposit contains only **composite** daily scores (dailySleep, dailyNAO, dailyPAO, …), not
  the item-level responses. Cronbach's α cannot be recomputed from the deposited data.
- **Audio stimuli (C25–C28):** 13/10/9 tracks, 32 tracks total, 15 playlists, 32–200 Hz. The
  audio files are not in the deposit (only the "Method" PDF); not computable from the data.
- **Procedural claims (C5–C9, C12–C14):** recruitment window, attrition counts (79/2/77/15/62),
  remuneration, IRB ID, eligibility — not present in the deposited data.
- **Full BF set:** only the sleep-happy BF was spot-checked (F3).

## 5. Code / version changes

| Component | Paper (p.10) | This audit |
|---|---|---|
| R | 3.6.3 | 4.6.1 (aarch64) |
| lme4 | 1.1-26 | 2.1.0 |
| lmerTest | 3.1-3 | 3.2.1 |
| effectsize | 0.4.5 | 1.0.3 |
| merTools | 0.5-2 | 1.0.0 |
| mlma | 6.1-1 | 6.4.1 (6.1-1 tested from CRAN archive) |
| brms / rstan | 2.16.1 | 2.23.0 / 2.32.7 |
| Python | — | 3.14.6 (statsmodels 0.15.0, pandas 3.0.3, numpy 2.5.1) |

Despite the version drift, all frequentist, ICC, Table 1/3/4/S1, contrast, Hommel, and
sensitivity results reproduce exactly. Mediation reproduces only under mlma 6.1.1 (F2); BFs show
minor drift (F3).

## 6. Conclusion

**Verdict: STRONG REPRODUCTION with two substantive caveats.** Every headline frequentist
statistic (Table 1, 3, 4, S1), the contrasts, the Hommel correction, and the two sensitivity
footnotes reproduce from the primitive source to published precision, confirmed in **two
independent languages** (R and Python). The published prose-vs-table CI contradiction (ADV-001)
persists but is a typo (F1). The one substantive robustness concern is the **mediation (Table 5)**
result, which is an artifact of `mlma` 6.1.1's bootstrap mean — under `mlma` 6.4.1 the indirect
effects become significant (F2). No headline conclusion (music improves sleep quality and
next-morning well-being vs pink noise) is changed by any finding.

## Evidence manifest

Outputs written under `[local audit workspace]` and `[local audit workspace]`:
- `run/verify_core_log.txt` — provenance, Table 1, Table 3 (R).
- `run/verify_freq_log.txt` — Table 4 (freq), Table S1, contrasts, Hommel, sensitivity (R).
- `run/verify_moderator_log.txt` — musical-experience moderation (R).
- `run/verify_py_log.txt` — independent Python/statsmodels recompute (Tables 1/3/4/S1, contrasts, Hommel).
- `run/verify_mediation_log.txt` — mediation under mlma 6.4.1 (R).
- `run/verify_mediation_611_log.txt` — mediation under mlma 6.1.1 (paper version) (R).
- `run/verify_ab_product_log.txt` — product-of-coefficients cross-check (R).
- `run/verify_bayes_spot_log.txt` — BF10 spot-check (sleep-happy) (R).
