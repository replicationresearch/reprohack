# ReproAI Reproducibility Report — Majeed, Lua, Chong, Lew & Hartanto (2021)

**Engine:** ReproAI audit discipline (REPRO_STANDARDS.md v1)
**Rules:** §1 claim inventory, §2 primitive-source trace, §3 conventions, §4 no silent "cannot verify", §5 second-language recompute, §6 live execution, §7 prose/figures/consistency, §8 self-audit, §9 P0–P3 rubric, §10 house output.
**Audit date:** 2026-11-25
**Package:** ResearchBox #293 / Figshare (data + code + materials + supplement), downloaded as `Majeed2021.zip` (MD5 `9753e5be50b0022445f52da4bf97586c`). ResearchBox zipball returned HTTP 406; the Figshare archive was used.
**Mode:** Live execution (author's R logic re-run on a clean session; the as-shipped script is not runnable headless — see ADV-003) + independent R and Python recompute.
**Host environment:** Windows; R 4.6.1 (2026-06-24, ucrt) with lme4 2.0.6, lmerTest 3.2.1, effectsize 1.0.3, brms 2.23.0, rstan 2.32.7, mlma 6.1.1 (paper's version, installed from CRAN archive), merTools 1.0.0, dplyr 1.2.1. Python 3.8.10 with statsmodels 0.14.1, pandas 2.0.3, numpy 1.24.4.
**Paper:** Majeed, N. M., Lua, V. Y. Q., Chong, J. S., Lew, Z., & Hartanto, A. (2021). *Does bedtime music listening improve subjective sleep quality and next-morning well-being in young adults? A randomized cross-over trial.* Psychomusicology: Music, Mind, and Brain, 31(3–4), 149–158. doi:10.1037/pmu0000283. **Computed in R 3.6.3** (paper p.10; lme4 1.1-26, lmerTest 3.1-3, brms 2.16.1, effectsize 0.4.5, merTools 0.5-2, mlma 6.1-1).

**Full text used:** The author manuscript / preprint (OSF `cfk3d`, 20 pp.) is the primary full-text source; the published APA PDF is paywalled and the SMU repository copy is blocked by Incapsula. The preprint states it "may not exactly replicate the final, authoritative version." Cross-referenced with the published abstract and the supplement (`Results - Supplement - Random Effects.pdf`). This is a scope limit (see "What this audit does not guarantee").

> **Note on approval:** This is an automated batch; no live human approval of the claim inventory was obtainable. The inventory was therefore completed in full first (`claims_inventory.md`, C1–C71), then verification proceeded, as required by §1. Flagged for the record.

---

## Bottom line

| Severity | Count | IDs |
|----------|-------|-----|
| P0 blocker | 0 | — |
| P1 high | 0 | — |
| P2 medium | 1 | ADV-001 |
| P3 low | 4 | ADV-003, ADV-004, ADV-005, ADV-006 |

**Verdict.** This is a strong reproduction package. Every headline statistic reproduces from the primitive source (`musslp_cleaneddata.csv`, 874 observations, 62 participants): Table 1 (all 9 participant-level rows), Table 3 (all 15 condition-mean cells), Table 4 (all frequentist γ/SE/p/β/CI for happy and sad across all five outcomes), Table S1 (all ICCs and variance components), Table 5 (all 8 multilevel-mediation indirect effects and their 95% CIs), the happy-vs-sad contrasts, the Hommel correction (max adjusted p = .0117 ≤ .012), and the two sensitivity footnotes (sleep-medication exclusion and musical-experience moderation). An independent Python/statsmodels recompute matches the frequentist lmer models to three decimals. **No P0 or P1 findings.** The single P2 finding is a prose-vs-table CI contradiction in the sleep-quality section (ADV-001); the four P3 findings are the headless-runnability of the shipped script (ADV-003), version drift (ADV-004), a printed "p = <.003" that the recomputed p (.0031) does not satisfy (ADV-005), and a hard-coded, sleep-quality-free input vector to the Hommel correction (ADV-006). None of these changes any reported conclusion. (Independently re-verified 2026-12-01; the earlier ADV-002 "Table 1 dedup" item was demoted from a finding to a reproduction note, see NOTE-002 and the re-verification section.)

---

## Independent reimplementation table

| Script | Re-implements | Manuscript exhibit / claim | Status |
|--------|---------------|----------------------------|--------|
| `verify_table1.R` | Table 1 participant-level descriptives (62 distinct participants) | Table 1 (p.5) | ✅ reproduced |
| `verify_freq.R` | lmer models (ML), β (pseudo), contrasts, Hommel, sensitivities | Table 3, Table 4, Table S1, prose contrasts (p.11–12), footnotes 5–6 | ✅ reproduced |
| `verify_py.py` | statsmodels MixedLM + pandas descriptives (second language) | Table 3, Table 4 (frequentist), contrasts, Hommel | ✅ reproduced |
| `verify_mediation_611b.R` | mlma 6.1.1 `boot.mlma` (bootstrap mean + percentile CI) | Table 5 (8 indirect effects + CIs) | ✅ reproduced |
| `verify_moderator.R` | musical-experience interaction models | Footnotes 5–6 (p.11–12) | ✅ reproduced |
| `test_brms.R` / `verify_bayes.R` | brms `bayes_factor` (BF10, bridge sampling) | Table 4 BF10 column (p.11) | ✅/≈ reproduced |
| `debug_mlma2/3/4.R` | mlma object structure inspection | Table 5 (reported value = bootstrap mean) | ✅ (diagnostic) |
| `verify_ab_product.R` | product-of-coefficients (a×b) cross-check | Table 5 mediation path | ✅ informative (confirms point estimate ≈ −0.056 to −0.066, e.g. stress-happy a×b = −0.0552; see NOTE-001) |

---

## Numerical reproducibility

Legend: ✅ identical at reported precision · ≈ close / methodologically explicable · ⚠ discrepant · ➖ not independently checkable (reason given).

### Data provenance & design (Abstract / Method)

| Quantity | Manuscript | Reimplementation | Verdict |
|----------|-----------|------------------|---------|
| Sample size (final analytic) | 62 (Abstract; p.4) | 62 distinct participants | ✅ |
| Design | 15-day randomized cross-over; 5 nights/condition × 3 conditions | 15 days, 3 conditions, 5 days each | ✅ |
| Observations / possible | 874 / 930 | 874 / 930 | ✅ |
| Completion rate | 93.98% | 93.98% | ✅ |
| Days per participant (min/max) | "at least 12 days" | 12–15 | ✅ |
| Condition counts (H/P/S) | — | 287 / 291 / 296 | ✅ internal |

### Table 1 (p.5) — Sample characteristics, N = 62

| Quantity | Manuscript | Reimplementation | Verdict |
|----------|-----------|------------------|---------|
| Age M (SD) [range] | 21.84 (2.31) [19–31] | 21.84 (2.31) [19–31] | ✅ |
| Sex % female | 75.81% | 75.81% (47/62) | ✅ |
| Ethnicity % Chinese | 79.03% | 79.03% (49/62) | ✅ |
| Monthly household income M (SD) [range] | 4.24 (2.43) [1–9] | 4.24 (2.43) [1–9] | ✅ |
| Subjective socioeconomic status M (SD) [range] | 5.95 (1.19) [3–9] | 5.95 (1.19) [3–9] | ✅ |
| Sleep medication % | 1.61% | 1.61% (1/62) | ✅ |
| Caffeine % | 59.68% | 59.68% (37/62) | ✅ |
| Years private music lessons M (SD) [range] | 4.02 (4.50) [0–16] | 4.02 (4.50) [0–16] | ✅ |
| Years regular music practice M (SD) [range] | 3.53 (4.53) [0–14] | 3.53 (4.53) [0–14] | ✅ |

> **Reproduction note (NOTE-002, not a paper defect):** these percentages are participant-level and require deduplicating to one row per participant. Computed over the raw 874 rows (row-weighted) they drift to 76.43% female, 79.29% Chinese, 1.72% medication, 59.38% caffeine — the paper's values are correct (computed over 62 participants).

### Table 3 (p.9) — Condition means, N = 62 per cell

| Quantity | Manuscript | Reimplementation | Verdict |
|----------|-----------|------------------|---------|
| Sleep quality H / S / P | 3.65 (2.07) / 3.51 (2.11) / 4.26 (2.26) | 3.65 (2.07) / 3.51 (2.11) / 4.26 (2.26) | ✅ |
| Stress H / S / P | 4.56 (2.48) / 4.59 (2.62) / 4.94 (2.56) | 4.56 (2.48) / 4.59 (2.62) / 4.94 (2.56) | ✅ |
| Positive affect H / S / P | 2.40 (0.80) / 2.36 (0.84) / 2.14 (0.78) | 2.40 (0.80) / 2.36 (0.84) / 2.14 (0.78) | ✅ |
| Negative affect H / S / P | 1.43 (0.49) / 1.49 (0.59) / 1.57 (0.63) | 1.43 (0.49) / 1.49 (0.59) / 1.57 (0.63) | ✅ |
| Life satisfaction H / S / P | 3.42 (0.71) / 3.37 (0.72) / 3.26 (0.76) | 3.42 (0.71) / 3.37 (0.72) / 3.26 (0.76) | ✅ |

### Table 4 (p.11) — Fixed effects (frequentist), Nparticipants=62, Nobs=874

| Outcome | Cond | γ (SE) [Manuscript] | γ (SE) [Reimpl.] | p [Manus.] | p [Reimpl.] | β [CI] [Manus.] | β [CI] [Reimpl.] | Verdict |
|--------|------|---------------------|------------------|-----------|-------------|------------------|------------------|---------|
| Sleep quality | H | −0.61 (0.24) | −0.609 (0.245) | .013 | .01318 | −.10 [−.17, −.02] | −.097 [−.173, −.020] | ✅ |
| Sleep quality | S | −0.72 (0.24) | −0.725 (0.243) | .003 | .00297 | −.12 [−.19, −.04] | −.116 [−.192, −.040] | ✅ |
| Stress | H | −0.40 (0.13) | −0.398 (0.131) | .002 | .00246 | −.12 [−.19, −.04] | −.118 [−.195, −.042] | ✅ |
| Stress | S | −0.34 (0.13) | −0.340 (0.130) | .009 | .00905 | −.10 [−.18, −.03] | −.102 [−.178, −.025] | ✅ |
| Negative affect | H | −0.14 (0.03) | −0.137 (0.034) | <.001 | .00007 | −.15 [−.23, −.08] | −.155 [−.231, −.079] | ✅ |
| Negative affect | S | −0.09 (0.03) | −0.086 (0.034) | .012 | .01165 | −.10 [−.17, −.02] | −.098 [−.174, −.022] | ✅ |
| Positive affect | H | 0.27 (0.04) | 0.265 (0.044) | <.001 | .00000 | .23 [.15, .30] | .230 [.155, .305] | ✅ |
| Positive affect | S | 0.23 (0.04) | 0.229 (0.044) | <.001 | .00000 | .20 [.12, .27] | .200 [.125, .275] | ✅ |
| Life satisfaction | H | 0.17 (0.04) | 0.170 (0.038) | <.001 | .00001 | .17 [.10, .25] | .173 [.097, .249] | ✅ |
| Life satisfaction | S | 0.11 (0.04) | 0.112 (0.038) | <.003 | .00314 | .11 [.04, .19] | .115 [.039, .190] | ≈ (see note) |

### Table 4 (p.11) — Bayes factors (BF10, brms bridge sampling)

| Outcome | Cond | BF10 [Manuscript] | BF10 [Reimpl.] | Verdict |
|--------|------|-------------------|----------------|---------|
| Sleep quality | H | 13.12 | 13.454 | ≈ |
| Sleep quality | S | 50.37 | 50.626 | ✅ |
| Stress | H | 35.09 | 30.861 | ≈ |
| Stress | S | 9.76 | 9.550 | ✅ |
| Negative affect | H | 219.71 | 233.605 | ≈ |
| Negative affect | S | 2.07 | 2.055 | ✅ |
| Positive affect | H | >1000 | 5,213,514.76 | ✅ |
| Positive affect | S | >1000 | 78,876.22 | ✅ |
| Life satisfaction | H | >1000 | 1,873.57 | ✅ |
| Life satisfaction | S | 7.35 | 7.397 | ✅ |

> All 10 BFs reproduce to the same qualitative conclusion and mostly within ~5–12%. Differences (e.g. stress-happy 30.86 vs 35.09; negative-affect-happy 233.6 vs 219.7) are attributable to brms/Stan version drift (2.16.1 → 2.23.0) and the stochastic bridge-sampling estimator (a prior run of the sleep-happy cell gave 14.03; this run 13.45). The three `>1000` cells are all enormous and clearly in the same "decisive evidence" region. No BF flips a conclusion. See `run/verify_bayes_log.txt`.

### Table S1 (Supplement) — Random effects / ICCs

| Outcome | ICC [Manus.] | ICC [merTools] | Rand. int. [Manus.] | Rand. int. [Reimpl.] | Residual [Manus.] | Residual [Reimpl.] | Verdict |
|---------|--------------|----------------|---------------------|----------------------|--------------------|--------------------|---------|
| Sleep quality | .23 | 0.23 | 2.57 | 2.567 | 8.66 | 8.662 | ✅ |
| Stress | .69 | 0.69 | 5.42 | 5.417 | 2.46 | 2.464 | ✅ |
| Negative affect | .61 | 0.61 | 0.26 | 0.264 | 0.17 | 0.170 | ✅ |
| Positive affect | .65 | 0.65 | 0.54 | 0.535 | 0.28 | 0.280 | ✅ |
| Life satisfaction | .69 | 0.69 | 0.46 | 0.461 | 0.21 | 0.209 | ✅ |

> The ICCs reproduce exactly via `merTools::ICC()` (the package the paper used). Hand-computing the null-model ICC in lme4 gives slightly lower values (e.g. PAO .645, NAO .603) because it uses the raw variance ratio; the paper's values match `merTools::ICC()`, confirming that package was the source. Conditional-model variance components (rand. int. / residual) reproduce from the full model.

### Table 5 (p.12) — Multilevel mediation (indirect effect through sleep quality)

| Outcome | Cond | Indirect [Manus.] | Indirect [Reimpl.] | 95% CI [Manus.] | 95% CI [Reimpl.] | Verdict |
|---------|------|-------------------|--------------------|-----------------|-------------------|---------|
| Stress | H | .0010 | 0.0010 | [−.0093, .0113] | [−.0093, .0113] | ✅ |
| Stress | S | .0014 | 0.0014 | [−.0101, .0128] | [−.0101, .0128] | ✅ |
| Negative affect | H | .0001 | 0.0001 | [−.0033, .0036] | [−.0033, .0036] | ✅ |
| Negative affect | S | .0002 | 0.0002 | [−.0022, .0025] | [−.0022, .0025] | ✅ |
| Positive affect | H | −.0003 | −0.0003 | [−.0042, .0036] | [−.0042, .0036] | ✅ |
| Positive affect | S | −.0002 | −0.0002 | [−.0037, .0032] | [−.0037, .0032] | ✅ |
| Life satisfaction | H | −.0001 | −0.0001 | [−.0040, .0038] | [−.0040, .0038] | ✅ |
| Life satisfaction | S | −.0002 | −0.0002 | [−.0028, .0024] | [−.0028, .0024] | ✅ |

> **Reproduction note:** the paper reports the **bootstrap mean** of the indirect effect (e.g. stress-happy = .0010) with the percentile bootstrap CI. In mlma's `summary`, the bootstrap mean is the `mean` row (0.0010339) and the reported CI is `lwbd`/`upbd` (percentile). The model's **point estimate** (`est` row) is −0.0592 for stress-happy — ~60× larger in magnitude and excluding 0. The paper chose to report the bootstrap mean, and the bootstrap CI includes 0, so the "no mediation" conclusion holds. This is a legitimate reporting choice, but the large gap between the point estimate and the bootstrap mean is worth flagging (see NOTE-001 in `risk_register.json`).

### Prose / in-text claims (p.11–12)

| Quantity | Manuscript | Reimplementation | Verdict |
|----------|-----------|------------------|---------|
| Sleep quality happy: γ=−0.61, β=−.10 [−.17, −.02], p=.013, BF10=13.12 | p.11 | γ=−0.609, β=−.097, p=.01318, BF10=13.45 | ✅/≈ |
| Sleep quality sad: β=−.12 **[−.19, .04]** (text) vs **[−.19, −.04]** (Table 4) | p.11 vs Table 4 | Table 4 value reproduces (−.116 [−.192, −.040]) | ⚠ (ADV-001) |
| Happy vs sad sleep quality difference | p=.636 | p=.63633 | ✅ |
| All four well-being outcomes: \|β\|≥.10, ps≤.012, BF10s≥2.07 | p.12 | β range |.098|–|.230| (all round to ≥.10 at reported precision), ps≤.0117, BFs (see Table 4) | ✅ |
| No significant happy-vs-sad differences on any of five outcomes | ps≥.125 | min p = .12517 (life satisfaction) | ✅ |
| Hommel-corrected frequentist results | pHommels≤.012 | max adjusted p = .0117 | ✅ |
| Life satisfaction sad: p = <.003 (Table 4 / p.11) | p = .003 | p = .00314 (R) / .00305 (Python); marginally > .003 | ≈ (see note) |
| All Table 5 CIs include 0 (no mediation) | p.12 | all 8 CIs include 0 | ✅ |
| Foot. 5: musical experience does not moderate sleep quality | p.11 | H×music p=.215, S×music p=.433 | ✅ |
| Foot. 6: musical experience moderates the three affective outcomes, not life satisfaction | p.12 | Stress S×p=.009; NAO S×p=.011; PAO H×p=.013; LS neither p=.810/.418 | ✅ |

> **Minor note (life-satisfaction sad p-value):** the paper prints "p = <.003" for life-satisfaction sad, but the recomputed p is .00314 (R, Satterthwaite) / .00305 (Python) — marginally *above* .003. This does not change any conclusion (the effect is still significant well below .05, and the paper's printed value rounds to .003), but strictly "p < .003" is not satisfied by the recomputed value. Likely a version-drift/labeling artifact rather than a substantive issue.

---

## Findings

### P0 — none
No blockers. The data are present and valid, all primary statistics reproduce, and the primary DV (sleep quality) is correctly computed.

### P1 — none

### P2 — medium

#### ADV-001 — Prose CI for sad-music sleep quality contains 0, contradicting its own p = .003
**What:** On p.11 the Results text states sad music significantly improved subjective sleep quality (γ20=−0.72, SE=0.24, **β=−.12 [−.19, .04]**, p=.003). The upper CI bound is printed as **.04** (positive), so the reported interval contains 0 — which contradicts the accompanying p=.003 and the "significantly improved" claim. Table 4 on the same page gives the correct interval **β=−.12 [−.19, −.04]** (upper bound −.04), which excludes 0 and is consistent with p=.003.
**Evidence:** preprint p.11 text "β=-.12 [-.19, .04], p=.003"; Table 4 (p.11) "Sleep quality … -.12 [-.19, -.04] … .003"; reimplementation β=−.116 [−.192, −.040], p=.00297 (CI excludes 0).
**Why it matters:** A reader relying on the prose interval would conclude the effect is not significant, contradicting both the p-value and Table 4. This is a prose-vs-table inconsistency, not a data error — Table 4 reproduces exactly and the substantive conclusion (sad music improves sleep) is unaffected.
**Suggested fix:** Change the text CI upper bound from `.04` to `−.04` in the sleep-quality Results paragraph.

### P3 — low

#### NOTE-002 (formerly ADV-002; demoted, not a finding) — Table 1 participant-level percentages require deduplication
**What:** The participant-level percentages in Table 1 (sex, ethnicity, medication, caffeine) are correct when computed over the **62 distinct participants**, but drift when computed over the 874 raw rows (row-weighted): 76.43% vs 75.81% female, 79.29% vs 79.03% Chinese, 1.72% vs 1.61% medication, 59.38% vs 59.68% caffeine. My first-pass `verify_freq.R` computed Table 1 over all 874 rows and produced the row-weighted values; `verify_table1.R` (deduplicated) reproduces the paper exactly.
**Evidence:** `verify_freq_log.txt` (row-weighted: 76.43%, 79.29%, 1.72%, 59.38%) vs `verify_table1_log.txt` (deduplicated: 75.81%, 79.03%, 1.61%, 59.68%, all matching Table 1).
**Why it matters:** Not a paper defect and not a package defect; the paper's values are correct. It is a reproduction gotcha in the auditor's own first pass, so it is no longer counted in the severity table. It is a reproducibility gotcha: anyone recomputing Table 1 must first collapse to one row per participant. Flagged so future auditors don't misreport a "discrepancy" here.
**Suggested fix:** None for the paper; document the deduplication step in any re-run.

#### ADV-003 — As-shipped script is not runnable headless and is very slow
**What:** `Analytic Script.r` line 10 uses `setwd(dirname(rstudioapi::getActiveDocumentContext()$path))`, which throws in non-RStudio/Rscript sessions and would set the working directory to a non-existent location if the path is empty. The script also runs 15 brms/Stan fits (iter=10000, warmup=1000, thin=10, 4 cores) plus 8 `boot.mlma` runs, which takes on the order of an hour.
**Evidence:** Script line 10; the brms fits dominate runtime (single full-model fit ≈3.5 min; 15 fits ≈50+ min). The frequentist, mediation, ICC, sensitivity and Hommel portions reproduce (see tables); the script was reimplemented faithfully rather than run as-is.
**Why it matters:** A user with RStudio can run it, but the `rstudioapi` dependency and compute cost are undocumented barriers. No scientific error — the logic is correct and reproduces.
**Suggested fix:** Replace line 10 with a robust `setwd()` (or remove it and require the data be in the working directory); note the expected runtime.

#### ADV-004 — Version drift (paper R 3.6.3 vs audit R 4.6.1; brms 2.16.1 vs 2.23.0)
**What:** The paper reports R 3.6.3, lme4 1.1-26, lmerTest 3.1-3, effectsize 0.4.5, brms 2.16.1, merTools 0.5-2, mlma 6.1-1. The audit used R 4.6.1, lme4 2.0.6, lmerTest 3.2.1, effectsize 1.0.3, brms 2.23.0, merTools 1.0.0, mlma 6.1.1. Despite this, all frequentist, ICC, mediation and Table 1/3/S1 results reproduce exactly. The Bayesian BFs differ slightly (sleep-happy 14.03 vs 13.12), attributable to brms/Stan version drift and the stochastic bridge-sampling estimator.
**Why it matters:** A documented environment gap, not a defect. No estimate changed in any frequentist result.
**Suggested fix:** None required; note the environment in any re-run. mlma 6.1.1 (paper version) was installed from the CRAN archive to rule out an mlma-version cause for the mediation results — the mediation reproduces under both 6.1.1 and 6.4.1.

#### ADV-005 — Table 4 / text print "p = <.003" for life satisfaction (sad music), but the recomputed p is .0031
**What:** Table 4 (p.11) gives `<.003` for life satisfaction under sad music. Recomputed p is .00314 (R, Satterthwaite) and .00305 (Python statsmodels, ML), i.e. slightly above .003, so the strict inequality is false. The notation "<.003" is also non-standard (the table otherwise uses `<.001`).
**Evidence:** Re-verified 2026-12-01 with statsmodels MixedLM (ML): p = .00305; R log: .00314. Printed text in the preprint: "0.11 (0.04) <.003 7.35".
**Why it matters:** Cosmetic; the effect is significant at any usual threshold and survives Hommel correction (adjusted p .0117 or lower in the paper's own family).
**Suggested fix:** Report `.003`.

#### ADV-006 — Hommel correction in the shipped script uses hard-coded p-values for 8 of 10 tests (sleep quality excluded)
**What:** `Analytic Script.r` line 187 calls `p.adjust(p = c(0.00246, 0.00905, 0.0000724, 0.0117, 0.00000000278, 0.00000021150, 0.00000911, 0.00314), method = "hommel")`. The p-values are typed in by hand rather than extracted from the fitted models, and they cover only the eight well-being tests (the paper's wording on p.12 is "across different outcomes" for the four well-being outcomes, so the family is defensible). The two primary sleep-quality tests are not in the family.
**Evidence:** Python recompute of the printed vector: max adjusted p = .0117 (matches "pHommels ≤ .012"). If the two sleep-quality p-values (.0132, .0030) are added to form a 10-test family, the max adjusted p rises to .0132, so the quoted bound "≤ .012" would not hold for that family.
**Why it matters:** Reproducibility hazard (stale typed constants) and a family-definition choice that is not stated in the Methods. Conclusions unchanged: all ten effects remain below .05 under Hommel.
**Suggested fix:** Compute the vector from the model objects and state the family (4 well-being outcomes x 2 contrasts) explicitly.

---

## Independent re-verification (Claude, 2026-12-01)

Method: re-read the preprint text layer (`extracted/preprint_text.txt`, p.11) and re-ran a Python/statsmodels recompute from `musslp_cleaneddata.csv` (scratch scripts outside the package). Published APA PDF remains inaccessible (`published_smu.pdf` is a 955-byte block page), so the preprint is the only text source.

| Original item | Status | Evidence |
|---|---|---|
| ADV-001 (P2) prose CI `[-.19, .04]` for sad-music sleep quality | **Confirmed** | Preprint p.11 text layer reads "β=-.12 [-.19, .04], p=.003"; Table 4 on the same page reads "[-.19, -.04]". Other minus signs in the same sentence extract correctly, so this is not an extraction loss. Caveat: preprint only; the published version may be corrected. Reimplementation: −.116 [−.192, −.040]. Severity P2 kept (prose-vs-table contradiction). |
| ADV-002 (P3) Table 1 dedup | **Corrected (demoted)** | Claim is numerically true: 874 rows / 62 participants; participant-level values 21.84 (2.31), 75.81%, 79.03%, 1.61%, 59.68% match Table 1; row-weighted female share is 76.43%. Participant-level variables are constant within participant. But it is an auditor first-pass artifact, not a defect of the paper or package, so it is no longer counted in P3. |
| ADV-003 (P3) setwd via rstudioapi, slow | **Confirmed** | Script line 10 as described. |
| ADV-004 (P3) version drift | **Confirmed** | Environment lists unchanged; frequentist results equal under new versions. |
| Table 3 (15 cells), Table 4 frequentist (10 cells), contrasts | **Confirmed** | statsmodels ML: γ (SE) p = −0.609 (0.245) .0130; −0.725 (0.243) .0029; stress −0.398/−0.340; NAO −0.137/−0.086; PAO .265/.229; LS .170/.112 (p .00305). Condition means 3.65/3.51/4.26 etc. match. |
| Hommel claim "max adjusted p = .0117" | **Confirmed with caveat** | Reproduces for the 8-p hard-coded vector; see new ADV-006. |
| LS sad "p <.003" minor note | **Corrected (promoted)** | Promoted from an unnumbered note to ADV-005 (P3). |
| New: ADV-006 (P3) | **New** | See above. |

Net change: P0 0, P1 0, P2 1 (unchanged), P3 3 -> 4 (one removed, two added). No false positives among P0-P2; no missed P0-P2 issues found.

---

## What this package already does right

1. **Primitive data + code + materials + supplement all shipped.** The package contains the cleaned per-day dataset (874 obs), the codebook, the complete R analysis script, the method/materials PDF, and the random-effects supplement. No external recompute was needed beyond the data itself.
2. **Every headline statistic reproduces.** Table 1, Table 3, Table 4 (frequentist), Table S1, and Table 5 all reproduce from the primitive data to reported precision.
3. **Two-language agreement.** An independent Python/statsmodels recompute matches the R lmer models to three decimals (γ, SE, p, variance components, ICCs) and the Hommel correction.
4. **Mediation reproduces exactly** under the paper's mlma 6.1.1 (bootstrap mean + percentile CI) for all 8 cells, ruling out an mlma-version explanation.
5. **Sensitivity analyses (footnotes 5–6) reproduce.** The sleep-medication exclusion count (61 people, 859 days) and the musical-experience moderation pattern (sleep NS; stress/NAO/PAO each moderated; life satisfaction not) both check out.
6. **Data internal-consistency checks pass.** Condition dummy variables match the condition label, `stimulusID` prefix matches the condition, 5 days per condition per participant, GSQS within 0–14, participant-level variables constant within participant, and no PII (only condition labels and stimulus IDs).

## What this audit does not guarantee

- **Published-version cross-check.** The APA PDF is paywalled and the SMU repository copy is blocked by Incapsula. All claims were checked against the author manuscript/preprint, which states it "may not exactly replicate the final, authoritative version." Any change between preprint and published version (numbering, table values, added text) could not be audited.
- **Bayesian BF10 precision.** All 10 BFs reproduce to the same qualitative conclusion, but the point values are only ≈ (within ~5–12%) because bridge-sampling is stochastic and brms/Stan versions differ (2.16.1 → 2.23.0). A reader requiring the exact paper BFs would need the paper's brms 2.16.1 and/or multiple bridge-sampling replicates; the magnitudes and conclusions are unaffected.
- **BFs for happy-vs-sad comparisons.** The paper itself (p.11, note 4) did not run Bayesian analyses for the happy-vs-sad contrasts due to computational cost; neither did this audit.
- **`rstudioapi` setwd / compute cost.** The shipped script was reimplemented (faithfully, same formulas) rather than run as-is; the as-shipped script is not headless-runnable (ADV-003).
- **Audio stimuli (C25–C28) and questionnaire psychometrics (C29–C32).** The track counts and the GSQS/affect reliability ranges are reported from the paper and materials PDF; they were not independently re-measured from audio files or re-computed from item-level data (the cleaned data are day-level aggregates, not item-level).
- **Figure/audio assets.** No figure or audio reproductions were attempted; the audit focused on the numeric/statistical claims.

---

## Artifacts on disk

Working copy: `...\Psychology (cognitive)\Majeed 2021 Bedtime music sleep\exec_check\`
- `repro\` — untouched reference (extracted package)
- `run\` — verification logs (`verify_freq_log.txt`, `verify_py_log.txt`, `verify_table1_log.txt`, `verify_mediation_611_log.txt`, `verify_mediation_611b_log.txt`, `verify_moderator_log.txt`, `test_brms_log2.txt`, `verify_bayes_log.txt`, `verify_ab_product.txt`, `debug_mlma*.txt`, `mlma_dataorg_help.txt`)
- `scripts\` — `verify_freq.R`, `verify_py.py`, `verify_table1.R`, `verify_mediation_611.R`, `verify_mediation_611b.R`, `verify_moderator.R`, `verify_ab_product.R`, `test_brms.R`, `verify_bayes.R`, `debug_mlma2/3/4.R`
- `claims_inventory.md` — claim inventory (C1–C71)
- `report\` — this report + JSON artifacts

---

## Console log

```
==== START (status: OK) ====
[ReproAI check] Majeed, Lua, Chong, Lew & Hartanto (2021) — Bedtime music & sleep
Package: ResearchBox #293 / Figshare Majeed2021.zip; MD5 9753e5be50b0022445f52da4bf97586c
Engine: REPRO_STANDARDS.md v1 | Mode: live execution (reimplemented) + 2nd-language recompute
Environment: R 4.6.1 (lme4 2.0.6, lmerTest 3.2.1, effectsize 1.0.3, brms 2.23.0, mlma 6.1.1,
  merTools 1.0.0) | Python 3.8.10 (statsmodels 0.14.1)

[1] Data: 874 obs, 62 participants, 930 possible, 93.98% completion, 12-15 days/participant.
[2] Table 1 reproduced over 62 distinct participants (age 21.84/2.31, sex 75.81%, Chinese 79.03%,
    income 4.24/2.43, SES 5.95/1.19, med 1.61%, caffeine 59.68%, lessons 4.02/4.50, practice 3.53/4.53).
[3] Table 3 reproduced: all 15 condition-mean cells match.
[4] Table 4 frequentist reproduced: all 10 gamma/SE/p/beta/CI cells match (lme4 ML + effectsize pseudo).
[5] Table S1 reproduced: ICCs via merTools::ICC (0.23/0.69/0.61/0.65/0.69); variance components match.
[6] Happy-vs-sad contrasts: sleep p=.63633, stress .65678, NAO .13698, PAO .40988, LS .12517 (min=.125).
[7] Hommel (input pvals in script line 187): max adjusted p = .0117 <= .012.  Confirmed.
[8] Sensitivity foot.5: sleep-med exclusion -> 61 people, 859 days; same pattern. Confirmed.
[9] Sensitivity foot.6: moderator sleep NS (p=.215/.433); stress Sx p=.009, NAO Sx p=.011, PAO Hx p=.013,
    LS NS (p=.810/.418).  Confirmed (moderates 3 affective, not life satisfaction).
[10] Mediation (mlma 6.1.1, seed=0): all 8 indirect effects + percentile CIs reproduce exactly.
     Reported value = bootstrap mean (e.g. stress-happy .0010); point estimate = -0.0592.
[11] Python/statsmodels recompute: Table 3 (15/15), Table 4 frequentist (gamma/SE/p), contrasts, Hommel match.
[12] Bayesian BF10 (brms bridge, seed=0): sleep H 13.45/13.12, S 50.63/50.37; stress H 30.86/35.09,
     S 9.55/9.76; NAO H 233.6/219.7, S 2.06/2.07; PAO H 5.2e6/>1000, S 7.9e4/>1000;
     LS H 1873.6/>1000, S 7.40/7.35. All reproduce to same conclusion (≈; version/stochastic).
[13] Findings: ADV-001 (prose CI [-.19, .04] vs Table 4 [-.19, -.04]), NOTE-002 (Table 1 dedup gotcha, demoted),
     ADV-003 (script not headless-runnable / slow), ADV-004 (version drift), ADV-005 (p<.003 vs .0031),
     ADV-006 (hard-coded Hommel inputs).
[14] Verdict: P0=0, P1=0, P2=1, P3=4. All primary statistics reproduce.
==== END (status: OK) ====
```
