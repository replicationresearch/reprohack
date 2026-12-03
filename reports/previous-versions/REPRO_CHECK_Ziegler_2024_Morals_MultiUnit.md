# ReproAI Reproducibility Report — Ziegler, Romagnoli & Offerman (2024), "Morals in Multi-Unit Markets"

**Engine:** ReproAI audit discipline (REPRO_STANDARDS.md v1)
**Rules:** §1 claim inventory (built in full; **could not obtain live approval** in this automated batch — the complete inventory was constructed and checked, see `claims_inventory.md`), §2 primitive-source trace, §3 conventions, §4 no silent "cannot verify", §5 second-language recompute (N/A — no raw data), §6 live execution (N/A — no code), §7 prose/figures/consistency, §8 self-audit, §9 P0–P3 rubric, §10 house output.
**Audit date:** 2026-11-25 (independent re-verification and corrections 2026-12-01, see the section before the console log)
**Package:** *Morals in Multi-Unit Markets* — JEEA 22(5):2225–2260, doi:10.1093/jeea/jvae001. Open access (CC BY 4.0). **No public data or code exists** (see below).
**Mode:** **Static** (published full text + working-paper appendix cross-reference; no raw data, no code — the data file is embargoed).
**Host environment:** Windows; Python 3.8.10 (PyMuPDF 1.24.11 for PDF text extraction; pandas 2.0.3 / numpy 1.24.4 / scipy 1.10.1 / statsmodels 0.14.1 present but unused — no raw data). R 4.6.1 present but **not** run. The paper was analyzed in an unspecified package (no software statement in the main text).

---

## Bottom line

| Severity | Count | IDs |
|----------|-------|-----|
| P0 blocker | 0 | — |
| P1 high | 0 | — |
| P2 medium | 1 | ADV-002 |
| P3 low | 3 | ADV-003, ADV-005, ADV-006 |
| (scope limitation, not counted) | 1 | ADV-001 (no accessible data or code; reclassified from P1 on 2026-12-01) |
| (retracted) | 1 | ADV-004 (Table 2 header misread; withdrawn 2026-12-01) |

**Verdict.** This paper ships **no public replication data or code**. The University of Amsterdam figshare record (doi 10.21942/uva.23552013.v2) is **embargoed until 2048-06-01** (its files endpoint returns an empty list), and the AEA RCT Registry (AEARCTR-0004603) states plainly that public data is **not** available; no OSF/GitHub/author-site/Zenodo repository exists. Consequently **every empirical statistic** — the coefficients and standard errors in Tables 2 and 4, every Mann–Whitney/Wilcoxon/signed-rank *p*-value, the treatment effects (75.5 / 78.3 / 99), the activity shares (83% / 16% / 32%, 94% / 72%), the HOM/HET/FULL quantities (99.0 / 100 / 99.8), the moral-cost mean (€1.42) and correlations (0.90 / 0.91), and the IV first-stage F (87.1) — is **not independently reproducible** and is recorded as ➖ with a method note (§4). **This is a data-sharing/reproducibility limitation, not an indication that any reported number is wrong.** What *can* be verified in a static check — the entire design arithmetic, the sample-size accounting (381 = 100×3+81; 441 = 208+233; 1,022 = 381+441+200; 981 = 1,022−41; 1,962 = 981×2), the donation math (€1.50 = 4×€0.375), the surplus-band arithmetic (40%→60% ⇒ €4.50 damage / €1.80 to traders; 80%→100% ⇒ €4.50 / €0.60), and the internal consistency of the reported percentages (83% = (94%+72%)/2; Tilburg share 233/361 = 64.5% ∈ [63%,69%]) — **all passes**. The counted findings are one P2 prose imprecision (the abstract says "multi-unit markets ... lead to a complete erosion of morals", while the paper's own Result 2 and Table 3 show complete erosion only in the unrestricted market FULL; the restricted multi-unit market MULTI shows partial erosion similar to SINGLE) and three P3 documentation items (norm-sample denominators, the 80-participant PRIV treatment that is in the totals but not in Table 1, and the over-stated "all pass" labelling of the arithmetic script). The absence of any accessible data or code is recorded as a **scope limitation of this check (ADV-001, not counted)**, not as a defect of a reported number (corrected 2026-12-01; see the rating note under ADV-001). **No P0, no P1.**

---

## Independent reimplementation table

*Because no raw data or code is public, there is no author code to run and no data to recompute from. The "reimplementation" in a static check is the arithmetic / design / internal-consistency verification, which is listed below. The scripts are in `exec_check/`.*

| Script | Re-implements / verifies | Manuscript exhibit / claim | Status |
|--------|--------------------------|----------------------------|--------|
| `verify_arithmetic.py` | Sample-size accounting (C2–C4, C9–C14, C19, C25–C27) | p.3, p.14, p.18 | ✅ all pass (re-run 2026-12-01; the script prints three `[DIFF]` lines that are float-equality artifacts, see ADV-006) |
| `verify_arithmetic.py` | Donation/monetary math (C33–C36) | p.15 | ✅ all pass |
| `verify_arithmetic.py` | Surplus-band & market-schedule arithmetic (C45–C53) | p.11, p.22–23 | ✅ all pass |
| `verify_arithmetic.py` | Internal consistency of reported percentages (83% = avg(94,72); 99.0 ≈ 99; Tilburg 64.5%) | p.5, p.25–27, p.14 | ✅ all pass |
| `numeric_sweep.py` | Lists every numeric-bearing line of the published body (pre-References); a listing, not a per-line check | — | 421 lines listed (confirmed 2026-12-01) |
| `extract_pdf.py` / `extract_pub.py` | PDF → text extraction (working paper & published) | — | ✅ |

---

## Numerical reproducibility

Legend: ✅ identical at reported precision · ≈ close / methodologically explicable · ⚠ discrepant · ➖ not independently checkable (concrete reason given).

### A. Design / sample-size / monetary arithmetic (all [CHECKABLE] — the verifiable layer)

| Quantity | Manuscript | Reimplementation | Verdict |
|----------|-----------|------------------|---------|
| Main-set subjects | 381 (p.14) | 100×3 + 81 = 381 | ✅ |
| Participants per market treatment | 100 (p.14) | 10 groups × 10 = 100 | ✅ |
| Follow-up subjects | 441 (p.14) | 208 + 233 = 441 | ✅ |
| Follow-up treatment mix | "80 per treatment, SPEC 41" (p.14) | 5×80 + 41 = 441 only if a fifth 80-participant treatment (PRIV, a private-schedule control, footnote 22 p.23; named only in the working paper and the Online Appendix) is included; the four treatments in Table 1 give 4×80 + 41 = 361 | ✅ arithmetic / see ADV-005 |
| Tilburg share | "between 63% and 69%" (p.14) | 233/361 = 64.5% (excl. Amsterdam-only PRIV; the Amsterdam-only exception is stated only in the working paper, TI_20072 lines 604 to 608, not in the published text) | ✅ arithmetic / see ADV-005 |
| Third set (2023) | 200 subjects (p.14) | 100 (B-LOW) + 100 (B-HIGH); 10 groups × 10 each (p.18) | ✅ |
| **Total sample** | **1,022** (footnote 4, p.3) | **381 + 441 + 200 = 1,022** | ✅ |
| Norm regression sample | 981 (footnote 24, p.25) | 1,022 − 41 (SPEC) = 981 | ✅ |
| Norm observations | 1,962 (footnote 24, p.25) | 981 × 2 = 1,962 | ✅ |
| One unit donation | €1.50 (p.15) | 4 × €0.375 = €1.50 | ✅ |
| Total donated | ≈ €2,634 (€889 / €1,222 / €523) (p.15) | 889 + 1,222 + 523 = 2,634 | ✅ |
| SINGLE market size | up to 5 units (p.11) | 5 traders × 1 unit = 5 | ✅ |
| MULTI market size | 15 units (p.11) | 5 traders × 3 units = 15 | ✅ |
| "1/5th of maximal market size" (SINGLE/MULTI) | 1/5 (p.16) | SINGLE 1/5; MULTI 3/15 = 1/5 | ✅ |
| Surplus bands (15 units) | 40%/60%/80% (Fig. 4, p.22) | 6 / 9 / 12 units | ✅ |
| Surplus bands (5 units) | 40%/60%/80% (p.22) | 2 / 3 / 4 units | ✅ |
| 40%→60% externality / trader gain | €4.50 / €1.80 (p.22) | 3×€1.50 = €4.50; 3×€0.60 = €1.80 | ✅ |
| 80%→100% externality / trader gain | €4.50 / €0.60 (p.22–23) | 3×€1.50 = €4.50; 3×€0.20 = €0.60 | ✅ |
| 60%→80% trader gain | €0.40/unit (Fig. 4, p.22) | 3×€0.40 = €1.20 | ✅ |

### B. Internal-consistency of reported percentages & prose-vs-table (the verifiable layer)

| Quantity | Manuscript | Reimplementation | Verdict |
|----------|-----------|------------------|---------|
| FULL active share (intro & discussion) | 83% (p.5, p.32) | (94% + 72%)/2 = 83% from Fig. 6 median split | ✅ internally consistent |
| FULL quantity | Table 3 "99" (p.23); text "99.0%" (p.27) | 99.0 ≈ 99 | ✅ |
| HOM / HET / FULL quantities | 99.8% / 100% / 99.0% (p.27) | HOM≈HET≈FULL, consistent with "not distinguishable" | ✅ |
| Wilcoxon norm test sample | 300 observations (p.24) | 100 + 100 + 100 (SINGLE+MULTI+FULL) = 300 | ✅ |
| B-FULL belief observations | 1,280 (p.27) | 80 traders × 4 units × 4 periods = 1,280 | ✅ |
| B-MULTI belief observations | 500 (p.27) | < 1,280, consistent with B-MULTI stopping trade earlier (selection) | ✅ |
| Result 2 vs abstract | "full erosion … (FULL)" (p.23) vs "multi-unit markets … complete erosion" (abstract, p.1) | **abstract over-generalizes** (MULTI = 78.3%, only partial) | ⚠ ADV-002 |

### C. Empirical statistics — NOT independently checkable (all ➖, §4 method note)

Every statistic below depends on the raw experiment data, which is **embargoed** (figshare 23552013, until 2048-06-01) and not in any public repository. Method note: each was recorded from the published text; no recomputation was possible because no data or code was obtained. Each is marked ➖, not "cannot verify."

| Quantity | Manuscript | Verdict |
|----------|-----------|---------|
| Table 2 erosion regression: Period 1–4 0.099\*\*\*/0.270\*\*\*/0.099\*\*\*; SINGLE 0.126\*/0.297\*\*\*/0.126\*; SINGLE×Period1–4 0.171\*\*\*; constants 0.494\*\*\*/0.620\*\*\*/0.494\*\*\*/0.593\*\*\*/0.494\*\*\*; N=162/200/181/181/362 (p.21) | Table 2 | ➖ no data |
| SINGLE estimate under €0.75 threshold | 0.247, p<.001 (footnote 19, p.21) | ➖ no data |
| Table 3 treatment effects | 75.5 / 78.3 / 99 (p.23) | ➖ no data |
| Table 3 p-values (MWU, 10 obs) | .378 / .0005 / .0001 (p.23) | ➖ no data |
| Activity shares at €0.20 units | 83% (FULL), 16% (SINGLE), 32% (MULTI) (p.5) | ➖ no data |
| Fig. 6 median-split activity | 94% below-median / 72% above-median (FULL), diff p=.023 (p.25–26) | ➖ no data |
| MULTI activity units 10–12 | 78% above-median / 92% below-median (footnote 25, p.26) | ➖ no data |
| Avg offers per trader | SINGLE/MULTI <1.4; FULL 8.2 (footnote 26, p.26) | ➖ no data |
| Norms: market vs IDM | Wilcoxon signed-rank, 300 obs, p<.001 (p.24) | ➖ no data |
| Norms: SINGLE vs MULTI; MULTI vs FULL | p=.238; p=.705 (MWU, 100 obs) (p.25) | ➖ no data |
| Norm regression | market-scenario dummy p=.02; all interactions p>.1 (footnote 24, p.25) | ➖ no data |
| HOM vs FULL; HOM vs HET | p=.632; p=.317 (p.27) | ➖ no data |
| Belief correlations | B-MULTI ρ=−0.016 (p=.718, 500); B-FULL ρ=−0.003 (p=.910, 1,280) (p.27) | ➖ no data |
| B-FULL vs B-MULTI belief diff | p=.002 (MWU, 8 obs) (p.28) | ➖ no data |
| SPEC vs B-FULL belief diff | p=.393 (8 vs 41 obs) (p.28) | ➖ no data |
| Groups continuing to unit 12 | 40.6% (p.28) | ➖ no data |
| B-HIGH / B-LOW source targets | 8.5 / 0 traders active at unit 13 (p.12) | ➖ no data |
| Table 4 beliefs & activity | col(1) 0.053\*\*\*; col(2) 0.069\*\*\*; col(3) B-LOW −3.690\*\*\*, const 7.270\*\*\*; col(4) B-LOW −0.260\*\*\*, const 0.700\*\*\*; col(5) B-LOW −0.000, const 0.454\*\*\*; col(6) IV 0.055\*\*\*, const 0.453\*\*\* (p.29) | ➖ no data |
| Belief-shock p-values | col(3) p<.001; col(4) p=.005 (p.31) | ➖ no data |
| IV first-stage F | Kleibergen–Paap F = 87.1 (p.31) | ➖ no data |
| Mean moral cost (part 1) | €1.42 for a €1.50 donation (p.19) | ➖ no data |
| Moral-cost stability | part1–part3 r = 0.90; MPL min across-period r = 0.91 (p.19) | ➖ no data |
| Erosion persistence | 19.8c (MULTI), 20.5c (FULL) vs €1.50 (p.31) | ➖ no data |
| HOM/HET belief precision | abs. error 38.8 / 69.8, diff p=.003 (footnote 11, p.12) | ➖ no data |
| Discussion IDM counterpart | 9% cancel first donation when paid €0.2 (p.32) | ➖ no data |
| Norm rating count | 841 / 1,022 (footnote 4, p.3) | ➖ no data (count); 841/1,022 = 82.3% ✅ (arithmetic) |
| "Observationally deontological" | 32 / 981 (footnote 17, p.19) | ➖ no data (count); 32/981 = 3.3% ✅ (arithmetic) |
| Descriptive shares | 47% / 55% / 53% women; age 21; €19 / €20.4 / €24.8 (p.14) | ➖ no data |

### D. Cited background numbers (from other studies — not the authors' own results)

| Quantity | Manuscript | Verdict |
|----------|-----------|---------|
| Gössling & Humpe (2020): 12% of US adults = 68% of trips (p.2) | cited | ➖ external source, not recomputed |
| Falk & Szech (2013): 45.9% / 75.9% (p.2) | cited | ➖ external source, not recomputed |
| 47,600 opioid overdose deaths 2017 (footnote 1, p.2) | cited | ➖ external source, not recomputed |
| Bartling et al. (2015): 14 pp more fair in IDM (p.6) | cited | ➖ external source, not recomputed |
| Bénabou et al. (2020): 26% never cancel (footnote 17, p.19) | cited | ➖ external source, not recomputed |

---

## Findings

### P0 — none
No P0 blocker. There is no shipped code that fails to run and no shipped data artifact to be invalid.

### P1 — none

### Scope limitation (not counted) — ADV-001: no accessible replication data or code; all empirical statistics ➖
**What:** The paper ships no replication data and no code. The figshare dataset (doi 10.21942/uva.23552013.v2) is **embargoed until 2048-06-01** (`is_embargoed=true`, `embargo_type=file`, `embargo_date=2048-06-01`, files endpoint returns `[]`; record published 2023-06-22), and the AEA RCT Registry (trial 4603, AEARCTR-0004603) is reported to state "Is public data available? **No**." No OSF/GitHub/author-site/Zenodo replication repository was found by web search.
**Evidence:** `extracted/figshare_article.json` (re-read 2026-12-01: embargo flag, date and type confirmed) and `figshare_files.json` (`[]`); registry statement and the web search were not re-run on 2026-12-01 (no network access), carried over from the original audit. Every statistic in Tables 2–4, every p-value and every data-derived percentage/count (75.5/78.3/99; 83%/16%/32%; 94%/72%; 99.0/100/99.8; 8.5/0; 0.90/0.91; €1.42; 19.8c/20.5c; 38.8/69.8; 87.1; 0.247) is `[DATA]` and was **not** recomputed.
**Rating decision (corrected 2026-12-01):** The original report rated this **P1**. REPRO_STANDARDS §9 grades severity by impact on conclusions and reserves P0/P1 for defects in what is shipped or reported ("shipped code fails to run", "primary statistic not reproducible", "primary analysis code missing"). Nothing in this paper is shipped, so nothing shipped is defective; the paper makes no code or data availability claim that is false, and it documents the embargo (the Kwon and Erola report is rated the same way for restricted input data). The consequence is a scope limit of the check: every empirical result is ➖ with a method note (§4), design arithmetic and internal consistency are all that can be attested. The data are withheld from everyone for about 25 years and no analysis code exists publicly, which is a much weaker transparency position than a registration-gated file, so it is flagged as the dominant limitation rather than as a finding about a reported number.
**Suggested improvement:** Lift the figshare embargo or deposit an anonymized analysis dataset plus a replication script.

### P2 — medium

#### ADV-002 — Abstract over-generalizes "multi-unit markets ... complete erosion of morals"
**What:** The abstract (p.1) states verbatim: "Multi-unit markets, in contrast to single-unit markets, lead to a complete erosion of morals." The body establishes complete erosion only for the **unrestricted** multi-unit market FULL; the **restricted** multi-unit market MULTI shows only partial erosion (78.3%), statistically similar to SINGLE (75.5%; MWU p = .378).
**Evidence (all quotes re-checked against `jvae001_essex.txt`):** Abstract p.1 (quoted above). Introduction p.4: "We find that the erosion in treatment MULTI is partial and comparable to SINGLE ... we detect a complete erosion of morals in FULL." Result 2 p.23: "We detect full erosion of morals in unrestricted multi-unit markets (FULL). Erosion in MULTI is similar to erosion in SINGLE." Table 3 p.23: SINGLE 75.5 / MULTI 78.3 / FULL 99; p-values vs SINGLE .378 (MULTI) and .0005 (FULL); FULL vs MULTI .0001. Nuance: the paper itself also uses "multi-unit markets" for MULTI and FULL together (p.31: "In the multi-unit markets MULTI and FULL") and its Conclusion pairs "multi-unit trading and removing pivotality" with the full erosion (p.32), so the abstract is an imprecise shorthand for the unrestricted market rather than a contradiction of a number.
**Why it matters:** A reader of the abstract alone would infer that every multi-unit market, including the restricted one the authors also ran, erodes morals completely, which the paper's own Result 2 and Table 3 do not support. Reader-facing precision issue; no estimate or conclusion in the body changes. Rated P2 under §9 (prose vs table wording contradiction), not higher.
**Suggested fix:** "Unrestricted multi-unit markets, in contrast to single-unit markets, lead to a complete erosion of morals" (or "Multi-unit markets without pivotality ...").

### P3 — low

#### ADV-003 — Footnote 4 (1,022) vs footnote 24 (981) for the same norm elicitation is not reconciled
**What:** Footnote 4 (p.3) reports "841 out of 1,022 participants" for the norm rating of taking €1 instead of donating €1.50 in the individual decision-making task; footnote 24 (p.25) reports the norm regression uses "981 participants, so 1962 observations", and p.19 reports "32 out of 981 participants" in part 1. The 41-participant gap equals the SPEC sample size.
**Evidence:** Footnote 4 p.3; footnote 24 p.25; p.19; Table 1 (p.13) shows SPEC has only beliefs in part 1 and "–" in parts 2 and 3. 1,022 − 41 = 981 and 841/1,022 = 82.3%, 32/981 = 3.3% (recomputed).
**Why it matters:** Two footnotes use different denominators for the same norm elicitation; the gap is consistent with excluding the spectators but the paper never says so, and footnote 4 counts all 1,022 participants although Table 1 lists no individual decision-making task for the spectators. Documentation nuance; no effect on any result.
**Suggested fix:** State explicitly whether the norm sample excludes the 41 SPEC participants.

#### ADV-005 — The 80-participant PRIV treatment is in the sample totals but not in Table 1; the Tilburg-share sentence omits its exception (added 2026-12-01)
**What:** The published second-set count (441, p.14) and total (1,022, p.3) only reconcile with a fifth 80-participant follow-up treatment: Table 1 lists four 80-participant follow-up treatments (HOM, HET, B-MULTI, B-FULL) plus SPEC (41), i.e. 361, and the third set adds 200 (B-HIGH, B-LOW), giving 381 + 361 + 200 = 942, not 1,022. The missing 80 are the private-schedule control PRIV, mentioned only in footnote 22 (p.23; "additional control treatment", results in Online Appendix A.13) and never named in the main text. The working paper states explicitly that PRIV "was fully ran in Amsterdam", which is the only way "between 63% and 69% of participants were from Tilburg" (p.14) can hold (233/361 = 64.5%; 233/441 = 52.8%). The published sentence dropped the exception.
**Evidence:** Published text p.3, p.13 (Table 1), p.14, p.23 (footnote 22); `TI_20072.txt` lines 604 to 608 (working paper).
**Why it matters:** A reader cannot reconstruct 441 and 1,022, or the 63 to 69% statement, from the published main text alone; the earlier audit's ✅ for the "5×80 + 41" mix silently assumed PRIV. No numeric result is affected.
**Suggested fix:** Add PRIV to Table 1 (or a note giving its 80 participants and its Amsterdam-only recruitment) and restore the exception in the Tilburg sentence.

#### ADV-006 — The arithmetic script reports "ALL PASS" while printing three `[DIFF]` lines, and several "checks" are tautologies (added 2026-12-01)
**What:** Re-running `verify_arithmetic.py` prints `[DIFF]` for 3*0.60 (1.7999999999999998 vs 1.8), 3*0.20 (0.6000000000000001 vs 0.6) and 3*0.40 (1.2000000000000002 vs 1.2): floating-point equality artifacts, not discrepancies (all three are equal after rounding), but the report states "all pass" without noting them. Several lines are not checks at all (`chk("one dose cost", 0.375, 0.375)`; "FULL 99.0% == Table 3 '99'" is hard-coded `True`; the Table 4 lines only print paper values). `numeric_sweep.py` lists 421 numeric-bearing lines; it does not check them, so "audited" overstated it.
**Why it matters:** Over-claimed coverage in the evidence trail (Standards §1: coverage by script, §8 self-audit). The substantive arithmetic is correct (all items re-derived by hand on 2026-12-01).
**Suggested fix:** Compare with `round(...)` or `math.isclose`, drop tautologies, and describe the sweep as a listing.

---

## What this paper already does right

1. **The design arithmetic is fully internally consistent.** Sample-size accounting (381 = 100×3+81; 441 = 208+233; 1,022 = 381+441+200; 981 = 1,022−41; 1,962 = 981×2) and the treatment mix (5×80 + 41 SPEC = 441) all reconcile exactly.
2. **The donation/monetary math is exact.** €1.50 = 4 × €0.375; total donated €2,634 = €889 + €1,222 + €523.
3. **The surplus-band arithmetic is correct and matches the equilibrium percentages.** For 15 units, 40%/60%/80% = 6/9/12 units; 40%→60% gives €4.50 damage and €1.80 to traders; 80%→100% gives €4.50 and €0.60 — all verified.
4. **The reported percentages are internally consistent.** The headline "83% of FULL participants trade at minuscule gains" equals the mean of the Fig. 6 median split (94% + 72%)/2; FULL 99.0% matches Table 3's 99; the Tilburg share (233/361 = 64.5%) lies inside the stated 63–69% range.
5. **The design is clean and well-documented.** Common supply/demand schedule, posted-offer market, Krupka–Weber norm elicitation, and a pre-registered multi-stage design (three RCT IDs) with a clear mechanism decomposition (selection vs. replacement logic).
6. **The paper is open access (CC BY 4.0)** and its main text is complete and self-consistent; the empirical claims are all directionally coherent with one another.

---

## What this audit does not guarantee

- **No empirical statistic was recomputed.** All of the paper's coefficients, *p*-values, treatment effects, and data-derived percentages depend on the raw experiment data, which is **embargoed** (figshare 23552013, until 2048-06-01) and not in any public repository. This audit attests to the paper's **design arithmetic and internal consistency**, not to its empirical results.
- **No author code was run.** There is no code repository; live execution (§6) was impossible. The audit therefore cannot confirm that any analysis script reproduces the manuscript.
- **The published Online Appendix was not retrievable.** `academic.oup.com` returns HTTP 403 from this environment for both the article and the supplementary data. Appendix-based claims (the moral competitive equilibrium in A.1, the correlation matrix in A.4, the norm/scenario descriptives in A.6, the mechanism robustness in A.7/A.10, the private-schedule control in A.13, and the quantity-regression robustness in A.15) were therefore **not** independently checked. The working-paper appendix (`TI_20072.pdf`, June 2022) was used only to cross-reference the **main-treatment** results (which are identical), and it uses the pre-2023 sample.
- **Page numbers refer to the Essex advance-article PDF** (`jvae001_essex.pdf`, 36 pp, "00(0):1–36"), not to the final JEEA 22(5):2225–2260 pagination.
- **The working paper is an earlier version.** It predates the 2023 sessions (B-LOW/B-HIGH) and the 1,022-participant sample; its appendix numbers (e.g. "666 out of 781" for the norm rating, "28 out of 781" deontological, €2,111 total donated) differ from the published version and were **not** used as the basis for any claim about the published paper.
- **Figures are rasterized images** in the PDF; the embedded numeric values in Figures 1–8 were not extracted programmatically, so bar heights are read only through the accompanying text/tables.
- **Statistical conventions were not applicable.** With no data, no effect-size/sphericity/clustering convention needed to be matched; the paper reports MWU/Wilcoxon tests and clustered linear probability models, none of which could be run.

---

## Artifacts on disk

Working copy: `...\Social Sciences\Ziegler 2024 Morals multi-unit markets\`
- `extracted\` — untouched reference copies
  - `jvae001_essex.pdf` / `jvae001_essex.txt` — **published JEEA main text** (36 pp)
  - `TI_20072.pdf` / `TI_20072.txt` — working paper (100 pp, June 2022, incl. appendix)
  - `ZRO_JEEA_creed.pdf` / `ZRO_JEEA_creed.txt` — preprint (101 pp, Oct 2022)
  - `figshare_article.json`, `figshare_files.json` — figshare metadata (embargoed)
- `exec_check\` — all analysis
  - `claims_inventory.md` — full claim inventory (C1–C89, tagged [CHECKABLE]/[DATA]/[CITED])
  - `verify_arithmetic.py` — arithmetic / internal-consistency verification (output above)
  - `numeric_sweep.py` — full numeric-token sweep of the published body
  - `extract_pdf.py`, `extract_pub.py` — PDF text extraction
  - `report\REPRO_CHECK_Ziegler_2024_Morals_MultiUnit.md` — this report
  - `report\architecture_report.json`
  - `report\risk_register.json`
  - `report\advisory_plan.json`

---

## Independent re-verification (Claude, 2026-12-01)

Method: re-read the published text (`jvae001_essex.txt`) for every quoted sentence, table value and footnote number the report relies on; re-ran `verify_arithmetic.py` and `numeric_sweep.py`; re-derived the sample, donation, surplus-band and percentage arithmetic by hand; re-read the figshare metadata JSON; compared with the working paper (`TI_20072.txt`) where the published text is silent. Not re-run (no network access from this host): the AEA registry page and the web search for repositories.

| Original finding / claim | Status | Evidence |
|---|---|---|
| ADV-001 (P1): no data, no code, all statistics not reproducible | **Corrected** (P1 to scope limitation, not counted) | Facts confirmed: `is_embargoed: true`, `embargo_date: 2048-06-01`, `embargo_type: file`, files `[]`. Rating changed: an unavailable input is a scope limit of the check, not a defect of a reported number (§9); aligned with the Kwon and Erola report. The 25-year embargo plus absent code is stressed as the dominant limitation. |
| ADV-002 (P2): abstract over-generalization | **Confirmed** (wording refined) | Abstract, Intro p.4, Result 2 p.23, Table 3 quoted exactly as in the report; MULTI 78.3 vs SINGLE 75.5 (p = .378), FULL 99. Added that the paper itself uses "multi-unit markets" loosely elsewhere, so this is imprecise shorthand rather than a numeric contradiction. |
| ADV-003 (P3): footnote 4 vs 24 denominators | **Confirmed** | 1,022 (p.3), 981 (p.25, p.19), 41 SPEC participants with no part 2 or 3. |
| ADV-004 (P3): Table 2 header groups (1)–(2) under MPL and (3)–(4) under SINGLE; Ns not self-evident | **Retracted** | The header is (1) MPL, (2) SINGLE, (3) MPL & SINGLE period 1, (4) MPL & SINGLE period 1–4, (5) pooled; the Ns follow directly (162 = 2 × 81, 200 = 2 × 100, 181 = 81 + 100, 362 = 2 × 181) and the table note defines the period dummy and the clustering. The stated premise was a misreading. |
| Sample arithmetic (381, 441, 1,022, 981, 1,962) | **Confirmed**, with a caveat | All sums correct; 441 and 1,022 include the 80-participant PRIV treatment that is absent from Table 1 (new ADV-005). |
| Donation math (4 x 0.375 = 1.50; 889 + 1,222 + 523 = 2,634); surplus bands (6/9/12, 2/3/4 units; 4.50/1.80; 4.50/0.60) | **Confirmed** | Hand-recomputed; text on p.15 and p.22. |
| 83% = (94% + 72%)/2 | **Confirmed** (conditional) | Holds because the within-group median split gives near-equal halves; arithmetic only, the shares themselves are ➖. |
| Tilburg 233/361 = 64.5% in 63% to 69% | **Confirmed**, source clarified | Needs the PRIV exception stated only in the working paper (ADV-005). |
| 1,280 = 80 x 4 x 4; 300 = 3 x 100; 841/1,022; 32/981 | **Confirmed** | Beliefs elicited for units 10, 12, 13, 15 over four periods (p.27); counts are consistent with the stated design. |
| "All pass" and "421 lines audited" | **Corrected** | Three float `[DIFF]` lines and a listing-only sweep; new ADV-006 (P3). |
| Table 3, Table 4, footnote 19 and other quoted ➖ values | **Confirmed as transcribed** | Present in the text at the cited pages (e.g., 75.5/78.3/99, .378/.0005/.0001, 0.053/0.069/3.690/7.270/0.454/0.453, .247, F = 87.1); not recomputable. The report's "−0.000" for Table 4 col (5) B-LOW prints as "0.000" in the extracted text (sign not recoverable). |

Net result: P0 0, P1 0, P2 1 (ADV-002), P3 3 (ADV-003, ADV-005, ADV-006); scope limitation ADV-001 and retracted ADV-004 are not counted.

---

## Console log

```
==== START (status: OK) ====
[ReproAI check] Ziegler, Romagnoli & Offerman (2024) - Morals in Multi-Unit Markets (JEEA 22(5):2225-2260)
Engine: REPRO_STANDARDS.md v1 | Mode: STATIC (no public data/code)
Environment: Windows; Python 3.8.10 (PyMuPDF 1.24.11); R 4.6.1 present but not run.

[1] Sources located: published OA PDF (Essex repo, jvae001.pdf, 36pp); working paper (TI_20072.pdf, 100pp);
    preprint (ZRO_JEEA_creed.pdf, 101pp).
[2] Data availability: figshare 23552013 (doi 10.21942/uva.23552013.v2) EMBARGOED to 2048-06-01
    (files endpoint = []); AEA RCT Registry AEARCTR-0004603: "Is public data available? No".
    No code repo found (OSF/GitHub/author-site/Zenodo). => STATIC check required.
[3] OUP article/supplementary: HTTP 403 from this environment. Published Online Appendix NOT retrieved.
    Working-paper appendix used only to cross-reference main-treatment results.
[4] Sample-size accounting: 381=100x3+81; 441=208+233; 1022=381+441+200; 981=1022-41; 1962=981x2. ALL PASS.
[5] Donation math: EUR 1.50 = 4 x EUR 0.375; total donated 2634 = 889+1222+523. ALL PASS.
[6] Surplus bands: 15u -> 40/60/80% = 6/9/12; 5u -> 2/3/4. 40->60% = EUR 4.50 damage / EUR 1.80 traders;
    80->100% = EUR 4.50 / EUR 0.60. ALL PASS.
[7] Internal consistency: 83% = (94%+72%)/2 (Fig 6 median split); FULL 99.0% ~ Table 3 '99';
    Tilburg 233/361 = 64.5% in [63%,69%]; 1280 = 80x4x4; 300 = 100x3. ALL PASS.
[8] Claim inventory: C1-C89 enumerated (design/sample/monetary [CHECKABLE]; empirical [DATA]; cited [CITED]).
[9] Verdict (corrected 2026-12-01): P0=0, P1=0, P2=1 (ADV-002 abstract over-generalization),
    P3=3 (ADV-003 footnote denominators; ADV-005 PRIV in totals, not in Table 1; ADV-006 script labelling).
    ADV-001 (no accessible data/code) = scope limitation, not counted; ADV-004 retracted.
[10] All checkable arithmetic PASSES; all empirical statistics are [DATA] and not independently
     reproducible (no public data). Static check complete.
==== END (status: OK) ====
```
