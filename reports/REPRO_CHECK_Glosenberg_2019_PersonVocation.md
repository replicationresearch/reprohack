# ReproAI Reproducibility Report — Glosenberg, Tracey, Behrend, Blustein & Foster (2019)

**Engine:** ReproAI audit discipline (REPRO_STANDARDS.md v1)
**Rules:** §1 claim inventory (approved), §2 primitive-source trace, §3 conventions, §4 no silent "cannot verify", §5 second-language recompute, §6 live execution, §7 prose/figures/consistency, §8 self-audit, §9 P0–P3 rubric, §10 house output.
**Audit date:** 2026-11-25 (independent re-verification by Claude: 2026-12-01, see last section; this report was corrected in place)
**Package:** OSF deposit `be5ja` — **data-only**, single file `Time vocational interest data - OSF.xlsx` (20,877,445 bytes; MD5 `4AE931CACD09EE41F7B47E16DE94074F`). No analysis code, no result tables, no occupational-rating data.
**Mode:** Static reimplementation (no author code shipped). Independent Python recompute of every summary value from the raw `Data` sheet.
**Host environment:** Windows; Python 3.8.10 with pandas 2.0.3, numpy 1.24.4, scipy 1.10.1, statsmodels 0.14.1, openpyxl, PyMuPDF. (No author code exists to run live; §6 N/A.)
**Paper:** Glosenberg, A., Tracey, T. J. G., Behrend, T. S., Blustein, D. L., & Foster, L. L. (2019). "Person-vocation fit across the world of work: Evaluating the generalizability of the circular model of vocational interests and social cognitive career theory across 74 countries." *Journal of Vocational Behavior*, 112, 92–108. doi:10.1016/j.jvb.2019.01.002. Analyses reported in JMP v13.

---

## Bottom line

| Severity | Count | IDs |
|----------|-------|-----|
| P0 blocker | 1 | ADV-001 |
| P1 high | 0 | none |
| P2 medium | 2 | ADV-002, ADV-007 |
| P3 low | 5 | ADV-003, ADV-004, ADV-005, ADV-006, ADV-008 |

**Verdict.** The deposit reproduces the **sample and all participant descriptives** (81,445 responses / 74 countries; 62% women; 78% at least undergraduate; 75% employed, n=61,163; US income plurality 40% in $50-99,999; occupation distribution; country-n distribution with US max 43,623 and Slovenia/Lithuania min 52), and the individual-level part of **Table 2** (age, gender, education, longstring means/SDs and all six L1 correlations). The **octant Correspondence Indices reproduce excellently** (72/74 within +-0.02; r=0.998 with Appendix A) and the **H1 octant regression finding reproduces** (neither economic development nor individualism significant). The **central defect is the RIASEC CI column of Appendix A (ADV-001, now rated P0 because it is the dependent variable of the only supported hypothesis, H1b):** it cannot be regenerated from the deposited data. Only 9/74 printed RIASEC CIs are within +-0.02 of the recomputed value (mean |diff| 0.098, max 0.387, r=0.46), although the same pipeline reproduces the octant CIs and the US RIASEC value (0.889). New in this re-verification: the printed RIASEC values are, as a set, almost exactly the recomputed values (sorted column-wise, mean |diff| 0.006; 63/75 identical at rounding, the rest one 1/36 step off), so they look like correct CIs **attached to the wrong countries**, not values from another scoring. No alternative item weighting or correlation type reproduces them (36 weight combinations, Pearson and Spearman). The paper's own **Table 2** (country-level r(octant, RIASEC)=.45, RIASEC with individualism .27, with economic development .31) and **Table 3** reproduce only with the printed column (my r=.44, .27, .30; Table 3 beta .36, p=.022); with correctly assigned RIASEC CIs r(octant, RIASEC)=.85 and the economic-development effect is null under every variant tested (beta .05 to .11, p .51 to .78), so "partial support for H1b" is not supported by the deposited data. A second Appendix A defect was found (ADV-007): the Cronbach-alpha columns "Data" and "Ideas" are mislabeled (printed Data = Things alpha in 75/75 rows; printed Ideas = true Data alpha in 75/75 rows; true Ideas alpha not printed). The H2 person-vocation-fit moderation results (Table 4) could **not** be verified, because they require O*NET occupational RIASEC ratings that are not in the deposit.

---

## Independent reimplementation table

| Script | Re-implements | Manuscript exhibit / claim | Status |
|--------|---------------|----------------------------|--------|
| `screen_analysis_sample.py` | Screening chain → analysis sample | §2.3.2; C1–C3 (81,445 / 74) | ✅ reproduced |
| `demo_table1.py` / `demo_table1b.py` | Participant descriptives | Table 1; C4–C10 (Participants) | ✅ reproduced |
| `build_country.py` | Country means (age/gender/edu/%employed/longstring) + octant & RIASEC CI | Appendix A covariates & CIs | ✅ covariates / ⚠ RIASEC CI |
| `rthor_us.py` | RTHOR port (Hubert & Arabie 1987) → US CI | p.6 (US RIASEC 0.89, octant 0.85) | ✅ reproduced |
| `rthor_all.py` | RTHOR for all 74 countries | Appendix A CI columns | ✅ octant / ⚠ RIASEC |
| `parse_appa_robust.py` | Appendix A covariate extraction | Appendix A (ind, eco dev) | ✅ reproduced |
| `reg_table3.py` | OLS country CI on covariates (n=67) | Table 3 | ✅ (paper CI as DV) / ⚠ (recomputed RIASEC) |
| `quantify_rias.py` | CI discrepancy quantification | Appendix A CI columns | ✅ analysis |
| `rias_search.py` / `rias_octmap.py` | Alternative RIASEC scorings | Appendix B → RIASEC CI | ⚠ none reproduce |
| re-verification scripts (2026-12-01, `reverify_2026-12-01\`) | sorted-distribution test, 36-weight grid, Spearman variant, alpha recompute, Table 2 L1/L2 | Appendix A RIASEC and alpha columns; Table 2; Table 3 | see sections below |

---

## Numerical reproducibility

Legend: ✅ identical at reported precision · ≈ close / methodologically explicable · ⚠ discrepant · ➖ not independently checkable (reason given).

### A. Sample / participant descriptives (§2.3.2, Participants, Table 1)

| Quantity | Manuscript | Reimplementation | Verdict |
|----------|-----------|------------------|---------|
| Analysis sample (C1–C3) | 81,445 responses / 74 countries | 81,445 / 74 (after dropping country-undetermined n=1,404; countries ≤50 n=1,433; Puerto Rico n=112) | ✅ |
| Female (C7) | 62% | 62.1% | ✅ |
| ≥ undergraduate (C6) | 78% | 77.9% (undergrad 40.2 + grad 37.7) | ✅ |
| Employed (C8) | 75% | 75.1% | ✅ |
| Employed n (C9) | 61,163 | 61,163 | ✅ |
| Mean age (C5) | 38 | 37.87 (age ≤ 99) | ✅ |
| Education: <HS / HS-GED / Voc / Undergrad / Grad | 1 / 11 / 10 / 40 / 38 | 0.9 / 10.8 / 10.4 / 40.2 / 37.7 | ✅ |
| Top-3 occupations | Management 17%, Business & Fin 12%, Education/Training/Library 9% | 16.9 / 11.5 / 9.0 | ✅ |
| Most frequent occupations | lawyer 3%, marketing mgr 2%, accountant 2% | 2.8 / 2.2 / 1.9 | ✅ |
| US income plurality | 40% in $50–99,999 | 40.2% | ✅ |
| Avg responses/country | 1087 (SD 5050); max 43,623 (US), min 52 (Slovenia & Lithuania) | 1087.4 / 5050.2 incl. Puerto Rico; 1100.6 / 5083.4 excl.; max 43,623; min 52 | ⚠ (ADV-003) |

### B. Correspondence Index (Appendix A) — RTHOR (Hubert & Arabie 1987)

Convention (declared up front): CI = (A − D)/(A + D + T); RIASEC circular order R-I-A-S-E-C (`ord` = [1,2,3,2,1,1,2,3,2,1,2,3,1,2,1], 72 predictions); octant circular order SF-Ma-BD-DP-Me-Na-Ar-He (`ord` = circular8, 288 predictions). Octant score = mean of 2 items; RIASEC score = weighted item sum (primary=2×, secondary=1×, per Appendix B). Pearson correlations; RTHOR port validated against RTHORR `randall.R`.

| Quantity | Manuscript | Reimplementation | Verdict |
|----------|-----------|------------------|---------|
| US octant CI (p.6) | 0.85, p<.001 | 0.854, p≈0.000 | ✅ |
| US RIASEC CI (p.6) | 0.89, p=.017 | 0.889, p≈0.015 | ✅ |
| Octant CI, all countries | Appendix A | 72/74 within ±0.02; mean\|Δ\|=0.0046; max 0.032; r=0.998 | ✅ |
| RIASEC CI, all countries | Appendix A | 9/74 within ±0.02; mean\|Δ\|=0.098; max 0.387; r=0.462 | ⚠ (ADV-001) |
| RIASEC CI vs octant CI correlation (same source) | Table 2: .45 (country level) | printed Appendix A r=0.444; recomputed r=0.852 | ⚠ (ADV-001) |
| Printed RIASEC column vs recomputed values, sorted independently of country (75 countries incl. Puerto Rico) | n/a | mean abs diff 0.006; 63/75 within rounding (0.006), 12/75 one 1/36 step (0.03) off | ⚠ values match as a set, not per country (ADV-001) |
| RIASEC CI, 36 alternative weightings (secondary/primary ratio 0 to 4 for S/E and C) | Appendix A | best: 12/74 within 0.011, mean abs diff >= 0.095 | ⚠ none reproduce |
| Cronbach alpha, US (People/Things/Data/Ideas) | text: .72 / .79 / .77 / .73 | 0.72 / 0.79 / 0.77 / 0.73 (8 items per scale) | ✅ |
| Cronbach alpha, Appendix A columns vs recomputed (75 countries) | headers Data, Ideas, People, Things | printed Data = recomputed Things (75/75); printed Ideas = recomputed Data (75/75); printed People = People (74/75); printed Things = Things (75/75) | ⚠ (ADV-007) |
| Share of non-US countries with alpha >= .70 (People/Things/Data/Ideas) | 43% / 97% / 87% / 68% | recomputed 41 / 97 / 85 / 68; from printed columns 42 / 97 / 97 / 86 | ≈ text vs data; ⚠ printed columns (ADV-007) |

### C. H1 country-level regression (Table 3, n=67)

Model: CI (RIASEC or octant) ~ Age + Gender + Education + Longstring + % employed + English prevalence + Individualism + Economic development. Regression n=67 = 74 − 7 (missing individualism: Qatar, Cyprus, Georgia, Mauritius; missing eco dev: Taiwan, UAE, Argentina).

| Quantity | Manuscript (RIASEC) | Reimplementation | Verdict |
|----------|---------------------|------------------|---------|
| R² | 0.25 | 0.243 (paper CI as DV) | ✅ |
| Economic development β (p) | 0.37 (.021) | 0.358 (.025) / 0.364 (.022) using printed CI (two English-prevalence reconstructions); **0.065 (.687) / 0.073 (.650) using recomputed CI**; 0.051 (.752) without English prevalence | ⚠ (ADV-001) |
| Individualism β (p) | 0.12 (.413) | 0.112 (.461) using paper CI; 0.001 (.995) recomputed | ⚠ (ADV-001) |
| % employed β | −0.31 * | −0.308 (.030) | ✅ |
| English prevalence β | 0.31 (b=0.08, SE=0.04; no star printed in Table 3) | 0.298 (.060) | ≈ (the earlier version of this report wrongly attributed a star) |
| Age / Gender / Education / Longstring β | 0.13 / 0.06 / 0.18 / 0.01 | 0.118 / 0.008 / 0.148 / −0.006 | ≈ |

| Quantity | Manuscript (octant) | Reimplementation | Verdict |
|----------|---------------------|------------------|---------|
| R² | 0.16 | 0.211 (recomputed octant CI) / 0.200 (paper octant CI) | ≈ |
| Economic development β (p) | 0.16 (.332) | 0.178 (.264) / 0.172 (.284) | ✅ |
| Individualism β (p) | 0.18 (.258) | 0.155 (.320) / 0.153 (.329) | ✅ |

Sensitivity of H1b to the RIASEC CI definition (re-verification; n=67, English-prevalence reconstruction as before; DV recomputed per country from the deposit):

| RIASEC CI variant | Economic development beta (p) | R² |
|---|---|---|
| Printed Appendix A values | 0.364 (.022) | 0.235 |
| Appendix B weights (primary 2, secondary 1), Pearson | 0.073 (.650) | 0.184 |
| Appendix B weights, Spearman | 0.106 (.506) | 0.194 |
| Unweighted item sums, Pearson | 0.066 (.672) | 0.222 |
| Unweighted, Spearman | 0.044 (.780) | 0.207 |
| Primary items only | -0.075 (.637) | 0.215 |

The null result for H1b with correctly assigned RIASEC CIs is therefore not an artefact of one scoring choice. Without the English-prevalence covariate the octant model reproduces Table 3 almost exactly (R²=0.155 vs 0.16; economic development beta 0.156, p=.336 vs 0.16, .332; individualism 0.179, p=.257 vs 0.18, .258), so the earlier R² gap (ADV-006) comes from the reconstructed covariate, not from the CI.

### C2. Table 2 (descriptives and intercorrelations) — added in re-verification

Individual level (employed respondents in the 74 countries, n=61,163):

| Quantity | Manuscript | Reimplementation | Verdict |
|---|---|---|---|
| Age M (SD) | 38.32 (12.22) | 38.31 (12.21) | ✅ |
| Gender (female) M (SD) | 0.62 (0.49) | 0.617 (0.486) | ✅ |
| Education M (SD) | 4.10 (0.96) | 4.096 (0.956) | ✅ |
| Longstring M (SD) | 3.41 (1.91) | 3.48 (1.98) (maximum run of identical answers over all 20 items; definition not given in the paper) | ≈ |
| L1 correlations age-gender / age-edu / age-longstring / gender-edu / gender-longstring / edu-longstring | -.10 / .07 / .04 / -.01 / .04 / -.10 | -.10 / .07 / .04 / -.01 / .04 / -.10 | ✅ (6/6) |

Country level (n=69-74 stated):

| Quantity | Manuscript | With printed RIASEC CI | With recomputed RIASEC CI | Verdict |
|---|---|---|---|---|
| r(octant CI, RIASEC CI) | .45 *** | .44 | **.85** | ⚠ ADV-001 |
| r(RIASEC CI, individualism) | .27 * | .27 (n=70) | .17 | ⚠ |
| r(RIASEC CI, economic development) | .31 ** | .30 (n=71) | .15 | ⚠ |
| r(octant CI, individualism) / (octant CI, economic development) | .30 * / .15 | .30 / .14 | same | ✅ |
| r(individualism, economic development) | .56 *** | .56 (n=67) | same | ✅ |
| Individualism M (SD) | 42.41 (23.99) | 42.46 (23.81), n=70 | | ✅ |
| Percentage employed M (SD) | 0.71 (0.08) | 0.709 (0.086) | | ✅ |
| Octant CI M (SD); RIASEC CI M (SD) | 0.72 (0.12); 0.77 (0.12) | 0.722 (0.112); 0.771 (0.122) (printed) | 0.722 (0.112); 0.769 (0.119) | ✅ (means and SDs are permutation invariant) |
| Table 2 note: n=69-74 | n=69-74 | pairwise n is as low as 67 (individualism with economic development) | | ⚠ ADV-008 |

The country-level rows show that the authors' **analysis** (not only the printed appendix) used the RIASEC values as printed: Table 2 and Table 3 reproduce with them and not with the correct ones.

### D. H2 person-vocation fit (Table 4, n=61,216) — not verifiable from deposit

P-V fit = Euclidean distance between interest scores and occupational ratings in the Data/Ideas × People/Things 2-D space. The **occupational ratings are O*NET 18.1 Holland RIASEC ratings** (§2.2.2), which are **not** in the OSF deposit. Without them P-V fit cannot be computed; the multilevel moderation results (education β=0.10; education×individualism β=0.02; education×eco-dev β=0.02; three-way β=0.01) could not be independently checked. **➖** (external data required).

---

## Findings

### P0 — blocker

#### ADV-001 — The Appendix A RIASEC Correspondence Indices cannot be the CIs of the countries they are printed against; the H1b finding rests on them (upgraded from P1)
**What:** The RIASEC CI column of Appendix A (the dependent variable of H1b in Table 3, and one of the two CI columns in Table 2) cannot be regenerated from the deposited responses using the documented procedure (Appendix B item to RIASEC mapping, primary=2x secondary, RTHOR / Hubert and Arabie 1987; 72 predictions). Only **9 of 74** match to +-0.02 (mean |diff| = 0.098; max = 0.387; r = 0.462). The octant CIs from the same data and code reproduce (72/74; r=0.998) and so does the US RIASEC value (0.889 vs 0.89, p=.017), which validates data, sample and algorithm. Large-n countries are affected too (Germany n=1117: printed .89, recomputed .78; Japan n=395: 1.00 vs .81; UAE n=415: .78 vs 1.00), so this is not sampling noise.
**Evidence (original):** `exec_check/CI_comparison.csv`; `quantify_rias.py`. Largest gaps: Cyprus 0.72 printed vs 0.333 recomputed; Guatemala 0.64 vs 0.889; Dominican Republic 0.81 vs 0.583; Costa Rica 0.89 vs 0.667; Japan 1.00 vs 0.806; Mauritius 0.33 vs 0.528. The printed RIASEC CIs correlate only r = 0.444 with the printed octant CIs (Table 2 of the paper itself reports .45), whereas recomputed RIASEC and octant CIs correlate r = 0.852.
**Evidence (added 2026-12-01):**
1. *Alternative formulas do not reproduce the column.* 36 combinations of secondary-item weights (ratio 0, .25, .5, 1, 2, 4 for the S/E items and the C items), Pearson and Spearman correlations, unweighted sums and primary-only sums: best case 12/74 within 0.011; mean |diff| never below 0.095 (`grid.py`). The weights stated in Appendix B give the best sorted-distribution agreement (see 2).
2. *The printed values are a close re-arrangement of the correct values.* Sorting the 75 recomputed RIASEC CIs (including Puerto Rico) and comparing them with the printed column (which is sorted by construction): mean |diff| = 0.006, 63/75 identical at the printed rounding, the remaining 12 one 1/36 step (0.03) away. The printed distribution (M .771, SD .122) matches the recomputed one (M .769, SD .119). A different scoring rule would not be expected to reproduce the whole distribution while failing per country. This points to CI values attached to the wrong countries (a merge, sort or paste error in the analysis file), not to a different formula. The mechanism itself could not be identified: the printed column is not a random permutation (rank correlation with the recomputed values is 0.45), and none of the simple orderings tested (alphabetical, first appearance, by n, by octant CI) reproduces the assignment, so this remains an inference.
3. *The analysis used the printed values.* Table 2 (r(octant, RIASEC)=.45; r(RIASEC, individualism)=.27; r(RIASEC, economic development)=.31) and Table 3 reproduce only with the printed column (.44, .27, .30; beta .36, p=.022); with correctly assigned values these are .85, .17, .15 and beta .07 (p=.65).
4. *H1b result under correct values.* Economic development beta between -0.08 and 0.11 (p between .51 and .78) in all six variants tested (table in section C). Individualism beta 0.006 (p=.97).
**Why it matters / severity:** Under section 9 of the standards a wrong primary dependent variable is P0. The reported "partial support for Hypothesis 1b" (economic development relates to RIASEC-based model validity, beta=.37, p=.021) disappears with the recomputed CIs; the octant results, the descriptives and H1a are unaffected. H2 (Table 4) contains the RIASEC model-fit term as a country-level predictor (`RIASEC model fit`, reported with a significance mark), so it may be affected as well; this could not be checked.
**Suggested fix:** Regenerate the RIASEC CI column from the deposited data with the Appendix B scoring, re-run Table 2, Table 3, Table 4 and the discussion of H1b, and issue a correction if the effect is null.

### P1 — none

No P1 findings after re-verification (ADV-001 was moved to P0).

### P2 — medium

#### ADV-002 — §2.3.2 screening narrative omits the Puerto Rico exclusion; stated arithmetic (81,557 / 75) differs from the reported (81,445 / 74)
**What:** §2.3.2 states the usable sample is derived from 84,394 responses / 193 countries, dropping country-undetermined (n=1,404) and countries with ≤50 responses (118 countries; n=1,433). That arithmetic yields **81,557 / 75 countries**. The reported sample is **81,445 / 74**. The missing step is excluding **Puerto Rico** (n=112; 1 country), which is documented only in the Appendix A note ("Puerto Rico* … not analyzed"), not in the screening narrative. I verified 84,394 − 1,404 − 1,433 − 112 = 81,445 and 193 − 118 − 1 = 74.
**Evidence:** §2.3.2 text; Appendix A row "Puerto Rico*, n=112"; `screen_analysis_sample.py`.
**Why it matters:** A reader reproducing the sample from §2.3.2 alone will obtain 81,557/75 and be unable to reconcile it with the reported 81,445/74. It also obscures the justification for excluding a U.S. territory (territorial status) rather than a sovereign state.
**Suggested fix:** Add the Puerto Rico exclusion to the §2.3.2 narrative and state the reason (territorial status), so the arithmetic closes to 81,445 / 74.

#### ADV-007 — Appendix A Cronbach-alpha columns "Data" and "Ideas" are mislabeled (new in re-verification)
**What:** In all 75 rows of Appendix A the printed "Data" alpha is identical to the printed "Things" alpha, which cannot be true for two different 8-item scales. Recomputing the four alphas from the deposit (People: items 1,11,8,18,2,12,7,17; Things: 4,14,5,15,3,13,6,16; Data: 2,12,3,13,1,11,4,14; Ideas: 6,16,7,17,5,15,8,18, from Appendix B) shows: printed Data = recomputed **Things** in 75/75 countries (+-0.006), printed Ideas = recomputed **Data** in 75/75, printed People = People in 74/75, printed Things = Things in 75/75. The true Ideas alpha is not printed anywhere.
**Evidence:** The recomputation reproduces the paper's own US text values exactly (People .72, Things .79, Data .77, Ideas .73) and the text's "acceptable in 43%, 97%, 87%, 68% of countries" (recomputed 41, 97, 85, 68 for non-US countries, rounding of the .70 cut explains the small gaps). The Appendix A US row instead shows Data .79, Ideas .77. Taking the printed columns at face value would give 97% (Data) and 86% (Ideas), contradicting the text.
**Why it matters:** The appendix contradicts the Method text, and a reader using Appendix A cannot recover the Ideas reliabilities. It also shows that Appendix A was assembled with at least one further column shift, which makes a misassignment of the RIASEC column (ADV-001) more plausible. No result depends on alpha (the authors explicitly do not analyse it), hence P2.
**Suggested fix:** Correct the column headers or values (Data should show the Data alpha, Ideas the Ideas alpha).

### P3 — low

#### ADV-003 — "Average responses per country 1087 (SD = 5050)" is computed including Puerto Rico, inconsistent with the 74-country analysis sample (downgraded from P2)
**What:** Participants text reports "average responses per country was 1087 (SD = 5050)." This matches the **75-country** set that includes Puerto Rico (1087.4 / 5050.2), not the **74-country** analysis sample (1100.6 / 5083.4). The maximum (43,623, US) and minimum (52, Slovenia and Lithuania) are correct for the 74-country set, so the mean/SD are computed on a slightly different country set than the analysis.
**Evidence:** Participants text; `avg_country.py` output.
**Why it matters:** Minor internal inconsistency in a descriptive statistic; the reported mean/SD does not correspond to the analysis sample.
**Added 2026-12-01:** the same 75-country basis explains §2.3.2 "missing values for individualism and economic development for five and four countries": Appendix A has 5 and 4 blank cells only when Puerto Rico is counted (4 and 3 among the 74 analysis countries; n=67 after listwise deletion is correct). The descriptive pipeline therefore included Puerto Rico while the analysis did not.
**Suggested fix:** Recompute the mean/SD on the 74-country analysis sample (1100.6 / 5083.4), or note that the figure includes Puerto Rico.

#### ADV-004 — "There were missing values for … education (n = 13)" cannot be reproduced; the deposit has 0 blank but 49 non-standard education strings (reworded and downgraded from P2)
**What:** §2.3.2 reports missing education values n=13. The raw `Data` sheet has **0** blank/NaN/"No response" education cells, so the figure cannot be reproduced as a count of empty cells. However, **49** of the 81,445 analysis rows (and of the 84,394 rows) carry education text outside the five English categories (translations such as "licenciatura", "Pós-graduação", lower-case English variants, garbled non-Latin strings). The authors presumably recoded most of these by hand and treated 13 as unclassifiable; this cannot be checked without their recode.
**Evidence:** `check_missing.py`; re-verification count of non-standard strings (49).
**Why it matters:** The deposit contradicts nothing, but the claim cannot be verified, and the shipped file contains free-text education values that must be recoded before use. Education is only a control. Original rating P2 was too high because the claim is unverifiable rather than contradicted (and the original wording "0 missing" ignored the 49 non-standard strings).
**Suggested fix:** Document the recoding of the 49 non-standard education strings (and which 13 were set to missing).

#### ADV-005 — "Age missing n = 2134" conflates two distinct mechanisms
**What:** §2.3.2 reports missing age n=2,134 and separately that responses were screened for age > 99. The deposit has **2,108** age values that are "No response" (non-numeric) and **26** values > 99 (max 99,854,340). 2,108 + 26 = 2,134, so the total is correct, but the paper treats out-of-range values as "missing" alongside true non-response. Added in re-verification: these counts refer to the **pre-screening 84,394 rows**; in the final 81,445-row analysis sample the counts are 2,019 and 26 (2,045 in total), so the sentence describes the sample before, not after, the exclusions it has just listed.
**Evidence:** `check_missing.py` (2,108 "No response"; 26 > 99); re-verification (2,019 + 26 in the analysis sample).
**Why it matters:** Labeling imprecision only; the age mean (37.87, ~38) reproduces after screening age>99.
**Suggested fix:** Separate "non-response (2,108)" from "out-of-range/screened (26)" in the screening description.

#### ADV-006 — H1 octant R² (0.20–0.21) exceeds the paper's (0.16); English-prevalence is a best-effort reconstruction
**What:** The octant regression reproduces the **significance** findings (neither eco dev nor individualism significant) but yields a higher R² (0.200–0.211) than the reported 0.16, and the English-language-prevalence coefficient (β=0.298, p=.060) is slightly below the reported β=0.31 (no significance mark in Table 3; b=0.08, SE=0.04). The English-prevalence covariate (Crystal 2010) is **not** in the deposit and was reconstructed by classification (19 countries flagged). Re-verification: the reconstruction is poor. Table 2 reports country-level r(English, octant CI)=.00, r(English, age)=-.20, r(English, longstring)=-.43, whereas the reconstructed vector gives .23, .04 and +.60. Dropping the covariate altogether reproduces Table 3's octant column almost exactly (R²=0.155; beta 0.156/.336 and 0.179/.257 vs 0.16/.332 and 0.18/.258), because the paper's English coefficient for octant is near zero (beta .03).
**Evidence:** `reg_table3.py`; country-level dataset.
**Why it matters:** The core octant H1 conclusion (no significant eco-dev/individualism effect) is robust, but the R² and the English-prevalence term are not exactly reproduced. This is a limitation of reconstructing an external covariate, not a defect in the paper's data.
**Suggested fix:** Publish the English-prevalence vector (it is a deposit gap, not a data error).

#### ADV-008 — Table 2 note states country-level n = 69-74, but pairwise n is as low as 67 (new in re-verification)
**What:** The Table 2 note gives n = 69 to 74 for the country-level correlations. With individualism missing for 4 and economic development for 3 of the 74 analysis countries (non-overlapping), the pairwise n for r(individualism, economic development) is 67, the same n as in Table 3. A range starting at 69 is not attainable with the Appendix A data (it would require missing individualism and economic-development values to overlap).
**Evidence:** Appendix A blanks (Qatar, Cyprus, Georgia, Mauritius for individualism; Taiwan, UAE, Argentina for economic development); `t2c.py`.
**Why it matters:** Minor descriptive inconsistency.
**Suggested fix:** State the exact pairwise n per cell.

---

## What this package already does right

1. **Primitive source is complete and clean for the descriptive/C1–C10 layer.** The single `.xlsx` holds all 84,394 responses; the screening chain (country-undetermined + ≤50 + Puerto Rico) reproduces 81,445/74 exactly.
2. **Octant-model CIs reproduce.** 72/74 within ±0.02, r=0.998 with Appendix A; the RTHOR port (validated against RTHORR and the paper's US values, octant 0.854 vs 0.85, RIASEC 0.889 vs 0.89) is sound.
3. **Appendix A covariates reproduce.** Country means for age, gender, education (1–5), individualism, and economic development match Appendix A to rounding (e.g., US education 4.03, gender 0.65, age 40.00, ind 91, eco dev 51,341).
4. **The H1 octant finding reproduces** (neither individualism nor economic development significant), and the regression machinery reproduces Table 3 approximately (not exactly: R²=0.235-0.243 vs 0.25; eco dev β=0.358-0.364 vs 0.37, p=.022-.025 vs .021, because the English-prevalence covariate is reconstructed) when fed the paper's Appendix A RIASEC values.
5. **Participant descriptives (C1–C10) all verify** — gender, education, employment, age, income, occupation categories and frequencies.
6. **Table 2 individual-level block reproduces** (means, SDs, all six correlations), and the alpha values quoted in the text for the US reproduce exactly.

---

## What this audit does not guarantee

- **H2 (Table 4) P-V fit moderation.** Not independently verifiable: it requires O*NET 18.1 Holland RIASEC occupational ratings (external, §2.2.2) which are absent from the deposit, plus the specific projection onto the Data/Ideas × People/Things 2-D space. The multilevel results (education β=0.10, interactions β=0.02, three-way β=0.01) were not recomputed.
- **English-language prevalence.** Reconstructed by classification (Crystal 2010), not taken from the paper; the exact vector was not available, so the R² and the prevalence coefficient in Table 3 are approximate.
- **Table 2 intercorrelations (C22).** Added in re-verification: individual-level block and the country-level cells that involve octant CI, RIASEC CI, individualism, economic development were checked (section C2); cells involving the reconstructed English-prevalence variable, age/gender/education/longstring with individualism and economic development were only spot-checked.
- **Table 4 / H2 and the RIASEC model-fit term.** Not recomputed; if ADV-001 is right, the country-level RIASEC predictor in Table 4 is also mis-assigned.
- **Individualism / economic-development provenance.** The values used match known Hofstede individualism and plausible GDP/capita figures and reproduce Table 3 when used as the paper's values, but the specific source versions (Hofstede et al. 2010; UNDP year) were not independently re-fetched.
- **No author code exists to run live (§6).** This is a static reimplementation from a data-only deposit; there is no shipped script to execute end-to-end.
- **RIASEC CI root cause.** The audit establishes that the Appendix A RIASEC CIs are not reproducible, that they are internally inconsistent with the octant CIs, and (re-verification) that they match the recomputed values as a set but not per country; the specific error (merge/sort/paste) cannot be identified without author code or an intermediate file.

---

## Artifacts on disk

Working copy: `...\Glosenberg 2019 Person-vocation fit\exec_check\`
- `claims_inventory.md` — approved claim inventory (C1–C22)
- `report\` — this report + JSON artifacts
- `appendixA_full.csv` — parsed Appendix A (country, n, RIASEC, octant, alphas, age, gender, edu, ind, eco dev)
- `computed_CI_all_countries.csv` — recomputed octant & RIASEC CI per country
- `CI_comparison.csv` — computed vs paper CI comparison
- `country_level_dataset.csv` — country-level covariates + CIs, merged with Appendix A
- `reverify_2026-12-01\` — scripts used in the independent re-verification (`ci.py`, `run1.py`, `run3.py`, `grid.py`, `alpha.py`, `t2.py`, `t2c.py`, `reg.py`, `t4.py`, `t5.py`, `miss.py`, `scr.py`). The JSON artifacts in this folder and `claims_inventory.md` were not updated; where they disagree with this report, this report prevails.

Reference copy (untouched): `...\extracted\Time vocational interest data - OSF.xlsx`, `...\extracted\glosenberg_2019.pdf`, `...\extracted\glosenberg_2019_fulltext.txt`.

Verification scripts (temp): `screen_analysis_sample.py`, `demo_table1.py`, `demo_table1b.py`, `build_country.py`, `rthor_us.py`, `rthor_all.py`, `parse_appa_robust.py`, `reg_table3.py`, `quantify_rias.py`, `rias_search.py`, `rias_octmap.py`, `check_missing.py`, `avg_country.py`.

---

## Console log

```
==== START (status: OK) ====
[ReproAI check] Glosenberg, Tracey, Behrend, Blustein & Foster (2019) — Person-vocation fit
Package: OSF be5ja (data-only); 20,877,445 B; MD5 4AE931CACD09EE41F7B47E16DE94074F
Engine: REPRO_STANDARDS.md v1 | Mode: static reimplementation (no author code)
Environment: Python 3.8.10 (pandas 2.0.3, numpy 1.24.4, statsmodels 0.14.1, scipy 1.10.1)

[1] Screening chain: 84,394 - 1,404 (country-undet) - 1,433 (118 countries <=50) - 112 (Puerto Rico)
    = 81,445 responses / 74 countries.  Confirmed.
[2] Descriptives: female 62.1%, >=undergrad 77.9%, employed 75.1% (n=61,163), age 37.87.
    Occupations: Management 16.9, Business&Fin 11.5, Education 9.0.  Confirmed.
[3] US income plurality $50-99,999 = 40.2%.  Confirmed.
[4] RTHOR (Hubert & Arabie 1987) port validated: US octant CI=0.854 (paper 0.85),
    US RIASEC CI=0.889 (paper 0.89).
[5] Octant CI (all countries): 72/74 within +-0.02, mean|d|=0.0046, r=0.998.  Reproduced.
[6] RIASEC CI (all countries): 9/74 within +-0.02, mean|d|=0.098, max=0.387, r=0.462.  NOT reproduced.
[7] Paper RIASEC vs paper octant CI r=0.444; recomputed RIASEC vs recomputed octant r=0.852.
[8] Table 3 (n=67) with PAPER RIASEC values: R2=0.243, eco dev beta=0.358 (p=.025).  Matches.
[9] Table 3 with RECOMPUTED RIASEC values: eco dev beta=0.065 (p=.687), R2=0.187.  Effect vanishes.
[10] Table 3 octant: neither eco dev nor individualism significant.  Reproduced.
[11] Missing data: age 2,108 "No response" + 26 >99 = 2,134 (matches); education missing = 0 (paper n=13).
[12] Avg responses/country 1087 (SD 5050) = incl. Puerto Rico (75 countries); analysis uses 74.
[13] Findings: ADV-001 (RIASEC CI not reproducible; H1b artifact), ADV-002 (Puerto Rico omission),
     ADV-003 (avg/country set), ADV-004 (education missing=0), ADV-005 (age missing conflation),
     ADV-006 (octant R2/English prevalence).
[14] Verdict (original run): P0=0, P1=1, P2=3, P3=2.  Descriptives and octant H1 reproduce; RIASEC H1b does not.
==== END (status: OK) ====

==== START RE-VERIFICATION 2026-12-01 (Claude) (status: OK) ====
[R1] RIASEC CI recomputed (Appendix B weights, Pearson, 72 predictions): 9/74 within +-0.02; mean|d|=0.098; r=0.462 (confirmed).
[R2] Sorted comparison, 75 countries incl. Puerto Rico: mean|d|=0.0064; 63/75 within 0.006; 12/75 one 1/36 step off; sorted r=0.996.
[R3] 36 weight combinations x Pearson: best 12/74 within 0.011, mean|d|>=0.095. Spearman, unweighted, primary-only: eco dev beta 0.044..0.106, p .51..0.78, aligned values.
[R4] Table 3 with printed RIASEC (n=67): eco dev beta 0.364, p=.022, R2=0.235. With recomputed: beta 0.073, p=.650, R2=0.184.
[R5] Table 2 country level: r(oct,RIASEC) printed .44 / recomputed .85 (paper .45); r(RIASEC,ind) .27/.17 (paper .27); r(RIASEC,eco) .30/.15 (paper .31).
[R6] Table 2 individual level (employed, n=61,163): age 38.31 (12.21), female .617 (.486), edu 4.096 (.956), longstring 3.48 (1.98) vs paper 3.41 (1.91); 6/6 L1 correlations identical.
[R7] Cronbach alpha recomputed: US .72/.79/.77/.73 (People/Things/Data/Ideas) = text. Appendix A: printed Data = Things 75/75; printed Ideas = Data 75/75.
[R8] Education: 0 blank, 49 non-standard strings; age: pre-screen 2,108+26=2,134, analysis sample 2,019+26.
[R9] Findings after re-verification: P0=1 (ADV-001), P1=0, P2=2 (ADV-002, ADV-007), P3=5 (ADV-003, 004, 005, 006, 008).
==== END (status: OK) ====
```

---

## Independent re-verification (Claude, 2026-12-01)

Method: rebuilt the pipeline independently from the raw `Data` sheet in Python (screening, RIASEC and octant CIs with the all-pairs 72/288-prediction RTHOR definition, Cronbach alphas, country covariates, standardized OLS), re-read the paper text (Participants, §2.3.2, §2.4, Tables 2 and 3, Appendices A and B) and checked every original P0/P1/P2 finding plus claims the first pass left unchecked (Table 2). No contact with the journal site. Scripts: `exec_check\reverify_2026-12-01\`.

| Original finding | Verdict | Evidence |
|---|---|---|
| ADV-001 (P1): RIASEC CI column not reproducible; H1b vanishes | **Confirmed and strengthened; upgraded to P0** | 9/74 within +-0.02 reproduced; H1b null in 6 alternative CI definitions (beta -0.08 to 0.11, p .51-.78). New: printed values match the recomputed ones as a set (mean abs diff 0.006), so they are mis-assigned rather than differently computed; the paper's Table 2 reproduces only with the printed values; Table 2 itself reports r(octant, RIASEC)=.45, which the correct CIs (.85) contradict. Question raised in the brief (is the claim a false positive caused by the CI formula or correlation type?): no, tested Pearson/Spearman and 36 weightings. |
| "Regression reproduces Table 3 exactly with printed values" | **Corrected** | beta .358-.364, p .022-.025, R² .235-.243 vs reported .37, .021, .25: approximate, limited by the reconstructed English covariate. |
| Table 3 English prevalence "β 0.31 *" | **Corrected** | no significance mark is printed for that row (b=.08, SE=.04). |
| ADV-002 (P2): Puerto Rico missing from §2.3.2 arithmetic | **Confirmed** (P2 kept) | 84,394 - 1,404 - 1,433 = 81,557 / 75 countries; Puerto Rico (112) closes to 81,445 / 74. |
| ADV-003 (P2): 1087 (SD 5050) computed with Puerto Rico | **Confirmed; downgraded to P3** | 1087.4 / 5050.2 with 75 countries; 1100.6 / 5083.4 with 74. Also explains "five and four countries" with missing individualism / economic development (Puerto Rico counted). |
| ADV-004 (P2): education missing n=13 contradicted by deposit (0 missing) | **Corrected; downgraded to P3** | 0 blank cells, but 49 non-standard education strings; the 13 is plausibly the authors' unclassifiable subset. Unverifiable, not contradicted. |
| ADV-005 (P3): age missing 2,134 conflates two mechanisms | **Confirmed, refined** | the count refers to the pre-screening 84,394 rows (analysis sample: 2,019 + 26). |
| ADV-006 (P3): octant R² too high, English prevalence reconstruction | **Confirmed, cause sharpened** | reconstruction contradicts Table 2 (r with longstring +.60 vs -.43 reported); omitting the covariate reproduces the octant column of Table 3 to two decimals. |
| Octant CI 72/74, descriptives, sample, US p-values | **Confirmed** | recomputed. |
| H2 / Table 4 not verifiable | **Confirmed (still open)** | O*NET ratings not deposited; the RIASEC model-fit term in Table 4 is probably affected by ADV-001. |
| New: ADV-007 (P2) | New | Appendix A alpha columns Data/Ideas mislabeled (75/75). |
| New: ADV-008 (P3) | New | Table 2 note n=69-74 vs pairwise n=67. |
| New (positive) | New | Table 2 individual-level block reproduced (means, SDs, 6/6 correlations); US alphas in the text reproduced. |

Net after re-verification: P0 1, P1 0, P2 2, P3 5.
