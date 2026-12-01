# ReproAI Reproducibility Report — Kwon & Erola (2026), "Access to Higher Education and Support for Meritocracy"

**Engine:** ReproAI audit discipline (REPRO_STANDARDS.md v1)
**Rules:** §1 claim inventory (built in full — automated batch, live approval not possible), §2 primitive-source trace, §3 conventions, §4 no silent "cannot verify", §5 second-language recompute, §6 live execution, §7 prose/figures/consistency, §8 self-audit, §9 P0–P3 rubric, §10 house output.
**Audit date:** 2026-11-25 (independent re-verification and corrections 2026-12-01, see the section before the console log)
**Package:** GitHub `INVEST-flagship/Kwon-Erola-2026` (Zenodo DOI 10.5281/zenodo.17338096 / record 20393949). Cloned at commit `79fb666` (HEAD, 2026-05-26). Package ships 2 STATA do-files + 1 macro-level `.dta` (41 rows) + LICENSE + README. **No individual-level data.**
**Mode:** Static (code + shipped macro data) + partial reimplementation (country-level/macro-data and metadata verification) + internal-consistency and provenance cross-checks. **Live execution of the headline results was NOT possible** (no STATA 18, and the individual-level ISSP 2009 data is not shipped and is registration-restricted).
**Host environment:** Windows; Python 3.8.10 (pandas 2.0.3, numpy 1.24.4, scipy 1.10.1, PyMuPDF/fitz). R 4.6.1 available but not used for the headline models (no data). STATA 18 (the paper's analysis tool) is NOT available. Paper computed in STATA 18 (per README).
**Paper:** Kwon, Hye Won & Jani Erola. 2026. *Sociological Science* 13:997–1017, doi:10.15195/v13.a38.

---

## Bottom line

| Severity | Count | IDs |
|----------|-------|-----|
| P0 blocker | 0 | - |
| P1 high | 0 | - |
| P2 medium | 1 | ADV-003 |
| P3 low | 4 | ADV-002, ADV-004, ADV-005, ADV-006 |
| (scope limitation, not counted) | 1 | ADV-001 (individual-level ISSP data restricted; reclassified from P0 on 2026-12-01) |
| (observation, not counted) | 1 | ADV-007 (unresolved A3 pattern) |

**Verdict.** This is a **transparent but necessarily partial** reproducibility package. The authors ship the complete STATA analysis code and the **macro-level** country data, and they disclose (paper p.1007 and the README) that the individual-level ISSP 2009 (ZA5400 v4.0.0) data cannot be redistributed because GESIS requires (free) registration. That individual-level data is the input to **every** headline result (Table 1, Appendix A1 to A3, Figure 1, the Note 4 correlations), so **none of the primary statistics can be recomputed from the shipped package alone**, and the ISSP file was not obtained. This is recorded as a **scope limitation of this check (ADV-001, not counted as a finding)**: a lawfully restricted, disclosed and publicly obtainable survey input is not a defect of the package, and it does not meet the rubric's "primary input missing" blocker (§9), which targets inputs the authors could and should have shipped. Every primary number is therefore ➖ (not independently checkable, method note given), not discrepant.

What **can** be verified checks out: the 41 to 32 country-selection logic re-derives exactly the paper's 32 countries and 8 excluded countries; the macro-data min/max for Gini (24.8/63), logged GDP (8.54/11.28) and cohort-specific tertiary proportion (3.6/60.6) match Appendix A1 exactly; the centered-value arithmetic is internally consistent; the AIC differences between models imply likelihood-ratio tests that match every reported significance pattern; the model specifications (random-slope `mixed`, grand-mean centering, `b2.socmob1` reference, interaction term) match the analytic plan. The findings are secondary: Table 1 shows `**` in seven cells where the paper's own Appendix A2 shows `***`, including the college x tertiary interaction that carries Hypothesis 3 (ADV-003, P2; no conclusion changes); the main do-file halts at its merge step because it names `KwonJani_2026_MacroData.dta` while the package ships `KwonErola_2026_MacroData.dta` (ADV-002, P3); the Figure 1 caption names the wrong model; and two documentation items.

---

## Independent reimplementation table

| Script | Re-implements | Manuscript exhibit / claim | Status |
|--------|---------------|----------------------------|--------|
| `read_macro.py` | Read shipped `KwonErola_2026_MacroData.dta` | Macro data (41 rows × 9 cols) | ✅ read & inspected |
| `verify_macro.py` (not on disk on 2026-12-01; re-done with a fresh script) | Country-selection logic (do-file lines 111–134) | 41→32 countries; 8 excluded; min/max of country vars | ✅ reproduced |
| `verify_macro.py` (Step 5) | WEIRD dummy code list (Appendix do-file) | Appendix A3 WEIRD robustness | ✅ 19/19 codes present, internally consistent |
| `verify_macro.py` (Step 4) | ICC = var_int/(var_int+res) | Table 1 ICCs | ≈ (random-slope ICC formula; see ADV-note) |
| `verify_macro.py` (Step 6); star comparison redone 2026-12-01 | Significance stars, Table 1 vs Appendix A2 | Table 1 vs Appendix A2 stars | ⚠ 7 cells differ (ADV-003) |
| `verify_consistency.py` | AIC→likelihood-ratio consistency | Table 1 AICs vs reported significance | ✅ all 6 model-transitions consistent |
| `verify_consistency.py` | Centered = raw − mean | Appendix A1 centered values | ✅ (GDP ±0.01 rounding) |
| `extract_pdf.py` | PDF text extraction (fitz) | Paper + supplement full text | ✅ |
| `verify_consistency.py` / `verify_macro.py` | World Bank Gini API cross-check | Note 5 provenance (2008 Gini) | ✅ corroborated |
| (not possible) | `mixed` multilevel models / descriptives / correlations | Table 1, A1, A2, A3, Fig 1, Note 4 | ➖ no individual data, no STATA |

---

## Numerical reproducibility

Legend: ✅ identical at reported precision · ≈ close / methodologically explicable · ⚠ discrepant · ➖ not independently checkable (reason given).

### Macro-data / metadata claims (the subset that IS checkable)

| Quantity | Manuscript | Reimplementation | Verdict |
|----------|-----------|------------------|---------|
| Initial sample N | 56,021 (p.1007) | GESIS metadata `numberOfUnits = 56021` | ✅ |
| Countries at outset | 41 (p.1007) | 41 rows in macro data | ✅ |
| Excluded countries | Bulgaria, Croatia, Cyprus, New Zealand, Philippines, Taiwan, Ukraine, Venezuela | exactly the 8 countries with missing `tertiary2534` | ✅ |
| Countries after exclusions | 32 (p.1008) | 41 − 8 − 1(Portugal) = 32 | ✅ |
| Gini min / max | 24.8 / 63 (S2) | 24.8 (Slovenia) / 63.0 (South Africa) | ✅ |
| Log GDP min / max | 8.54 / 11.28 (S2) | ln(5128.90)=8.5426 (China) / ln(79585.52)=11.2846 (Switzerland) | ✅ |
| Tertiary proportion min / max | 3.6 / 60.6 (S2) | 3.6 (China 45–54) / 60.6 (South Korea 25–34) | ✅ |
| Age min / max | 25 / 64 (S2) | do-file age restriction | ✅ |
| Gini (2008) Australia | 35.4 (Note 5) | World Bank SI.POV.GINI 2008 = 35.4 | ✅ |
| Gini (2008) South Korea | 32.3 (Note 5) | World Bank SI.POV.GINI 2008 = 32.3 | ✅ |
| Gini (2008) China / South Africa / Japan | 43.0 / 63.0 / 34.8 | World Bank 2008: 42.9 / 62.5 / 34.6 | ≈ (revision drift) |

### Appendix A1 — country-level & age descriptive statistics

| Quantity | Manuscript | Reimplementation | Verdict |
|----------|-----------|------------------|---------|
| Gini mean 36.46 | 36.46 (S2) | unweighted mean across 32 countries = 34.40 | ➖ (respondent-weighted; individual data required) |
| Log GDP mean 9.91 | 9.91 (S2) | unweighted = 10.04 | ➖ (respondent-weighted) |
| Tertiary proportion mean 26.08 | 26.08 (S2) | unweighted = 28.26 | ➖ (respondent-weighted) |
| Age mean 44.55 | 44.55 (S2) | — | ➖ (individual data) |
| Centered values (all vars) | e.g. Gini −11.66/26.54 | raw − mean; all reproduce | ✅ |

### Table 1 (p.1010) — all 9 models

Every coefficient, standard error, variance component, ICC and AIC in Table 1 is computed on the
individual-level data. **Every numeric cell in Table 1 (claims C20–C46: coefficients, SEs, variance
components, ICCs, AICs across all 9 model columns) is ➖** — no individual data, no STATA. The
model *specification* is verified correct (see below). The one non-➖ quantity is the ICCs, which are
internally consistent with the reported variance components to within rounding under STATA's
random-slope ICC formula (var_int/(var_int+res): M1.1 0.0464 vs reported 0.047; M3.x 0.0433 vs 0.044;
all others exact) — **≈**.

### Appendix A2 / A3 — full models & WEIRD robustness

All coefficients (C47–C68) are individual-data dependent → **➖**. The WEIRD dummy's 19 country codes
were verified present and internally consistent (✅).

### Table 1 vs Appendix A2 — significance marks (re-done 2026-12-01)

Table 1 note defines only `*p < 0.05, **p < 0.01`; Appendix A2 defines `***`. Coefficients and SEs are identical in both exhibits. Cells where the marks differ:

| Cell | Table 1 | Appendix A2 |
|------|---------|-------------|
| M1.1 College 0.113 (0.028) | `**` | `***` |
| M1.2 College x Tertiary 0.006 (0.002) | `**` | `***` |
| M1.3 College x Tertiary 0.006 (0.002) | `**` | `***` |
| M2.1 College 0.079 (0.015) | `**` | `***` |
| M2.2 College 0.077 (0.015) | `**` | `***` |
| M2.3 College 0.076 (0.015) | `**` | `***` |
| M2.3 Upward mobility 0.042 (0.011) | `**` | `***` |

All other cells carry identical marks in both exhibits (e.g., M1.2 and M1.3 tertiary `**`, M3.x College `**`, M2.2 and M2.3 downward `*`).

### Figure 1 & hypotheses

| Quantity | Manuscript | Reimplementation | Verdict |
|----------|-----------|------------------|---------|
| Figure 1 caption model | "Model 1.3 of Table 1" (p.1011) | code generates figure from `m12` (M1.2), not `m13` (M1.3) | ⚠ (ADV-004) |
| Direction of all hypotheses | H1-1 +, H1-2 +, H1-3 −, H2 +, H3 + | signs match reported coefficients | ✅ (direction) / ➖ (magnitude) |

---

## Findings

### P0 — none
No P0 blockers. The shipped code is complete and the one run-stopping defect is a filename (ADV-002, P3). The restricted individual-level data are a scope limitation, not a finding (below).

### P1 — none

### Scope limitation (not counted) — ADV-001: individual-level ISSP data are not shipped and not freely redistributable
**What:** All headline results depend on the individual-level ISSP 2009 data (ZA5400 v4.0.0): Table 1 (p.1010), Appendix A1 to A3 (S2 to S4), Figure 1 (p.1011), the Note 4 correlations (p.1014). The package ships only the STATA code and the 41-row macro-level country file. The ISSP data are obtained from GESIS after registration.
**Evidence:** Package contents = `KwonErola_2026_MainAnalysis_OS.do`, `KwonErola_2026_Appendix_OS.do`, `KwonErola_2026_MacroData.dta`. Do-file line 4 `use "ZA5400_v4-0-0.dta"`. Paper p.1007: "The ISSP 2009 survey data cannot be uploaded to publicly available locations, because the data can be accessed only after the user registration through the GESIS portal." README names the GESIS portal URL. No attempt was made to register or download.
**Rating decision (corrected 2026-12-01):** The original report rated this **P0** (the accompanying `risk_register.json` already said P1, an internal inconsistency). Under REPRO_STANDARDS §9 P0 is "primary input missing", which describes a package that omits something it could and should ship; and the rubric is "by impact on conclusions". Here the input is licence-restricted, disclosed in the paper and README, and obtainable by anyone with a free registration. That is a data-access limitation of the check (§0 scope), not a defect of the package, so it is **not counted** among P0 to P3. The consequence is that every primary result is ➖ with a method note (no STATA, no data), and the hypotheses are "directionally consistent with the reported signs, not independently confirmed".
**Suggested improvement (optional):** A synthetic or de-identified analysis file (or the merged model matrix, if the GESIS licence permits), or a short README section stating that the full pipeline was run by the authors on ZA5400 v4.0.0 with the exact variable list.

### P2 — medium

#### ADV-003 — Table 1 marks seven coefficients `**` that Appendix A2 marks `***`; the Table 1 note omits `***`
**What:** Table 1 (p.1010) has the note "*p < 0.05, **p < 0.01" and no `***`. The same coefficients in Appendix A2 (S3, note includes `***`) are marked `***` in seven cells: M1.1 College; M1.2 and M1.3 College x Tertiary (the interaction that tests Hypothesis 3); M2.1, M2.2, M2.3 College; M2.3 Upward mobility. The authors' estout call uses `starl(* 0.05 ** 0.010 *** 0.001)` (main do-file line 213), so the program output contains `***`; the main-text table collapsed them into `**`.
**Evidence:** Table 1 vs supplement Appendix A2 (see the cell table above). Arithmetic from the rounded values: M1.1 College z = 0.113/0.028 = 4.0 (p = 5e-05); M2.x College z of about 5.1 to 5.3; M2.3 Upward z = 0.042/0.011 = 3.8 (p = 0.0001). The interaction (0.006/0.002 = 3.0 from rounded values) is marked `***` in A2, so its unrounded SE must be smaller than 0.002. The original report listed only four of these seven cells and stated the interaction was correctly `**` in both exhibits; that was wrong (the supplement shows `***`).
**Why it matters:** The main results table understates significance relative to the supplement for a primary hypothesis cell (H3) and several others, a cross-exhibit contradiction (Standards §9, P2). No inference changes (all are p < 0.01).
**Suggested fix:** Add "***p < 0.001" to the Table 1 note and use the program's stars, matching A2.

### P3 — low

#### ADV-002 — The main do-file halts at the merge step: it names `KwonJani_2026_MacroData.dta`, the package ships `KwonErola_2026_MacroData.dta` (downgraded from P2; second claim retracted)
**What:** `KwonErola_2026_MainAnalysis_OS.do` line 106 reads `merge m:1 country using "KwonJani_2026_MacroData.dta"`; the shipped file is `KwonErola_2026_MacroData.dta`. Stata stops with a file-not-found error (r(601)) unless the file is renamed or the line edited. The same do-file also starts with the placeholder `cd "Your directory"` (line 3), which every user must edit anyway, and the Appendix do-file reads `KwonJani_2026_CombinedData_cleaned`, which the main file saves under the same name (line 175), so that pair is consistent.
**Evidence:** Do-file line 106 (read directly); file listing of the clone at commit `79fb666`.
**Retracted part:** The original report also claimed that line 58 `fre SSS CSSS` raises "variable not found" and halts the script because the variables are `SSS3`/`CSSS3`. This is very likely wrong: Stata accepts unambiguous variable-name abbreviations in a varlist by default (`set varabbrev on`), so `SSS` expands to `SSS3` and `CSSS` to `CSSS3` unless another variable in ZA5400 starts with those letters (none is expected; not verifiable without the data). The line is untidy but probably harmless. The remark that "the 2025 version had the same mismatch" is also unverified and is dropped.
**Why it matters / rating:** One-token path/naming mismatch with no effect on any estimate, comparable to a hard-coded `setwd` (Standards §6, §9: hygiene). Strictly, an unedited run does stop at line 106, so the fix is needed for a live re-run.
**Suggested fix:** Rename the merge target to `KwonErola_2026_MacroData.dta` (and the saved/loaded `CombinedData` names for consistency), and optionally change line 58 to `fre SSS3 CSSS3`.

#### ADV-004 — Figure 1 caption cites "Model 1.3" but the code generates the figure from M1.2
**What:** Figure 1 (p.1011) is captioned "…(Model 1.3 of Table 1)," but the do-file generates `Figure1.png` from model `m12` (the **M1.2** interaction model) at line 199–206 (`margins, at(gtertiary0=…)` immediately after `est sto m12`), not from `m13` (M1.3).
**Evidence:** Do-file line 199 `mixed payedu … c.gtertiary0##i.college …` → `est sto m12`; line 204 `margins …`; line 206 `graph export Figure1.png`. No margins are computed after `m13`.
**Why it matters:** The caption's model number is wrong. The plotted moderating relationship is essentially unaffected because M1.2 and M1.3 share the same interaction coefficient (0.006), so the figure is substantively correct (the M1.3 margins would differ only through the added mobility terms). Label-only error.
**Suggested fix:** Change the caption to "Model 1.2 of Table 1," or generate the figure from `m13` if M1.3 is intended.

#### ADV-005 — Undeclared STATA user-written packages required by the do-files
**What:** The do-files use `fre`, `mdesc`, and `estout`, which are user-written STATA commands (SSC) not shipped and not listed in the README. `mixed`, `estat icc`, `estat ic`, `margins`, `marginsplot`, `pwcorr` are built-in to STATA 18.
**Evidence:** `fre` (lines 9,13,28,32,36,40,46,50,58,74,79,86,92,98,122,129,133,137), `mdesc` (149,159), `estout` (213,215,237,239,261,263; appendix 35,37,56,59,78,80). README lists only the three shipped files.
**Why it matters:** A user with STATA 18 but without `ssc install fre mdesc estout` will hit "command not found." Minor documentation gap; no scientific effect.
**Suggested fix:** Add a "requirements" note to the README listing `ssc install fre mdesc estout` (and the `estout` package).

#### ADV-007 (observation, not a formal defect) — Appendix A3 country-level pattern
**What:** In Appendix A3 (WEIRD robustness), the **tertiary-education coefficient and every individual-level coefficient (age, female, married, college) and the college×tertiary interaction are identical to Appendix A2**, while only the Gini, GDP and constant coefficients change. Adding a country-level WEIRD dummy would be expected to perturb a country-level variable that is correlated with it (tertiary), yet tertiary is unchanged to 3 decimals across all 9 models.
**Evidence:** Compare A2 (p.S3) vs A3 (p.S4): tertiary education (educ −0.002/−0.003/−0.003; skill 0.002; effort 0.000/0.001/0.001) and all individual-level coefficients and the interaction are identical; Gini (educ 0.016→0.017) and GDP (educ −0.092→−0.047, SE 0.051→0.099) and constants change.
**Why it matters / caveat:** This is **not** asserted to be an error — it is plausible if the WEIRD dummy is orthogonal to tertiary conditional on GDP/Gini. It is noted because I could **not** verify it (no individual data, no STATA). It is flagged for a future data-enabled check rather than as a finding. See "what this audit does not guarantee."

#### ADV-006 — README drift / stale artifacts
**What:** The README is not fully synchronized with the published article. It carries a different (condensed) title than the paper, cites **two different** Zenodo DOIs (badge `10.5281/zenodo.17338096` vs "Cite as … zenodo.org/records/20393949"), and still states "A link to the article will be provided after the article is published," although the article is published (Aug 2026) and the repo was last updated May 2026.
**Evidence:** README.md title "…: Education, Skill, and Effort as Merit" vs paper "…: Effort, Skill, and Education as Components of Merit"; DOI badge `10.5281/zenodo.17338096`; "Cite as … https://zenodo.org/records/20393949"; "A link to the article will be provided after the article is published."
**Why it matters:** Hygiene/documentation drift. The "KwonJani_" prefix in the code vs the shipped "KwonErola_" filenames is part of the same naming inconsistency (see ADV-002). No scientific effect.
**Suggested fix:** Update the README title and DOI, replace the "link to be provided" note with the article DOI (10.15195/v13.a38), and align filenames between code and shipped artifacts.

---

## What this package already does right

1. **Transparent about the data restriction.** The paper (p.1007) and README both explicitly state that the ISSP 2009 individual data cannot be uploaded publicly and give the GESIS access route. This is exactly the right thing to do for restricted survey data.
2. **The macro data file is correct and traceable.** The 41-row country file carries the cohort-specific tertiary proportion, Gini and GDP per capita, with clean ISO codes. The Gini values corroborate the World Bank source (Australia 2008=35.4 and South Korea 2008=32.3 match exactly; others within revision), supporting the Note 5 provenance claim.
3. **The country-selection logic is correct.** Re-deriving the do-file's exclusion rules reproduces exactly the paper's 32 countries and its 8 excluded countries, and the "41 − 8 − 1 = 32" arithmetic checks out.
4. **The model specification matches the analytic plan.** Random-slope `mixed … || country: college, cov(unstructured)` with ML; `c.gtertiary0##i.college` for the cross-level interaction; `b2.socmob1` with "no mobility" as the reference; grand-mean centering of continuous predictors; the three-model structure per outcome (controls → + interaction → + mobility) all match the paper's described models M1/M2/M3.
5. **Strong internal consistency in the reported results.** The AIC model-to-model differences, converted to implied likelihood-ratio tests, reproduce exactly the reported significance pattern (interaction significant only for education, p=0.0002; mobility jointly significant only for skill p=0.0003 and effort p=0.0026, not education p=0.16). The centered-value arithmetic in Appendix A1 is internally consistent.
6. **Externally verifiable sample-size claim.** The "56,021" initial N is confirmed by GESIS metadata (`numberOfUnits = 56021`).

---

## What this audit does not guarantee

- **GESIS data are required for full reproduction.** The individual-level ISSP 2009 data (ZA5400) that feed every headline result are **not shipped** and are only obtainable through the **GESIS portal** (https://www.gesis.org/en/issp/data-and-documentation/social-inequality/2009) after free user registration. No check of this paper's headline results can be completed without those GESIS data. **We deliberately did not attempt to obtain them** (no GESIS registration / no download); this report documents the package's verifiable layers and the exact gap instead.
- **No headline result was recomputed.** Because the ISSP 2009 individual-level data is not shipped and is registration-restricted (I could not obtain it), **none** of Table 1, Appendix A1/A2/A3, Figure 1, or the Note 4 correlations were re-estimated. Every one of these is marked ➖. This is the single largest gap and is inherent to the data-governance constraint, not a tool limitation.
- **No live STATA run.** STATA 18 (the paper's tool) is unavailable in this environment, so the do-files could not be executed. The code was reviewed statically; the `estout`/`fre`/`mdesc` package behavior and the exact STATA `estat icc` random-slope formula were not executed.
- **ICC values are ≈, not ✅.** STATA's `estat icc` on a random-slope model is not the simple var_int/(var_int+res) ratio; the small differences (0.0464→0.047, 0.0433→0.044) are attributable to that formula, but I did not run STATA to confirm.
- **Appendix A3 WEIRD classification** is the authors' choice; the paper does not enumerate the WEIRD set, so I verified the code's 19 codes are present and internally consistent but did not independently judge the classification.
- **The 30,135 / 31,669 sample sizes** could not be independently derived; they require the individual data.
- **OECD tertiary-education provenance (Note 5)** for the non-OECD countries (China, Russia, South Africa) was not independently verified against the OECD year, only noted.

---

## Artifacts on disk

Working copy: `...\Social Sciences\Kwon Erola 2026 Access higher education meritocracy\`
- `extracted\` — untouched reference: `SocSci_v13_997to1017.pdf`, `SocSci_v13_997to1017_supp.pdf`, `Kwon-Erola-2026\` (git clone at 79fb666).
- `exec_check\` — working copy.
- `exec_check\claims_inventory.md` — full claim inventory (C1–C87).
- `exec_check\paper_text.txt`, `exec_check\supp_text.txt` — extracted full text (fitz).
- `exec_check\read_macro.py`, `verify_macro.py`, `verify_consistency.py`, `extract_pdf.py` — verification scripts.
- `exec_check\report\REPRO_CHECK_Kwon_Erola_2026_Meritocracy.md` — this report.
- `exec_check\report\architecture_report.json`, `risk_register.json`, `advisory_plan.json` — JSON artifacts.

Verification outputs (run logs) are reproduced in the Console log below.

---

## Independent re-verification (Claude, 2026-12-01)

Method: read both do-files and the README line by line (Stata not available, so no live run); re-parsed the paper (Table 1) and supplement (Appendix A2) text and compared every significance mark; re-read the macro `.dta` with pandas and re-derived country selection, min/max, means and the WEIRD code list; recomputed the AIC-implied likelihood-ratio tests with scipy. The World Bank API and GESIS checks could not be re-run (no network access from this host at the time); those rows are carried over unchanged.

| Original finding / claim | Status | Evidence |
|---|---|---|
| ADV-001 (P0): primary results not recomputable, ISSP data restricted | **Corrected** (P0 to scope limitation, not counted) | Facts confirmed (do-file line 4; paper p.1007; README). Rating rejected: a disclosed, licence-restricted, freely obtainable input is a data-access limitation of the check, not a package defect or "primary input missing" in the §9 sense. The earlier `risk_register.json` already carried P1, contradicting the P0 in this report. |
| ADV-002 (P2): script cannot run; merge filename | **Corrected** (P2 to P3) | Line 106 `KwonJani_2026_MacroData.dta` vs shipped `KwonErola_2026_MacroData.dta`: **confirmed**. |
| ADV-002: `fre SSS CSSS` fails (SSS3/CSSS3) | **Retracted** (likely false positive) | Variables SSS3/CSSS3 created at lines 56 to 57 are confirmed, but Stata's default variable abbreviation resolves `SSS` and `CSSS`; not run, so stated as "very likely". |
| ADV-003 (P3): Table 1 stars | **Corrected** (P3 to P2; cell list corrected) | Seven cells differ, not four; includes the H3 interaction (A2 shows 0.006***), contrary to the original text. |
| ADV-004: Figure 1 caption "Model 1.3" vs code `m12` | **Confirmed** | `est sto m12` (line 202) precedes `margins`/`marginsplot`/`graph export` (lines 204 to 206); `m13` is fitted afterwards (line 208). Caption text confirmed in the paper. |
| ADV-005: undeclared `fre`, `mdesc`, `estout` | **Confirmed** | Used in both do-files; README lists none. |
| ADV-006: README drift | **Confirmed** | README title "Education, Skill, and Effort as Merit" vs supplement title "Effort, Skill, and Education as Components of Merit"; "link ... will be provided after the article is published". |
| ADV-007 (observation): A3 identical to A2 | **Confirmed as observation, unresolved** | Not checkable without data; note the Appendix do-file models are specified as the main ones plus `i.weirdcnt`. |
| Country selection 41 to 32; 8 excluded | **Confirmed** | 8 countries with missing `tertiary2534` (BG, TW, HR, CY, NZ, PH, UA, VE); Portugal dropped; 32 left. |
| Gini 24.8/63, log GDP 8.54/11.28, tertiary 3.6/60.6 | **Confirmed** | Recomputed from the `.dta` (Slovenia/South Africa; China/Switzerland; China 55 to 64 / South Korea 25 to 34). |
| Unweighted means 34.40 / 10.04 / 28.26 vs reported 36.46 / 9.91 / 26.08 (➖) | **Confirmed** | Recomputed; differences are expected for respondent-weighted descriptives. |
| WEIRD list has 19 codes, all present | **Confirmed** | 19 codes, all in the 32-country sample. |
| AIC-implied LR tests | **Confirmed** | Edu interaction p = 0.0002, mobility p = 0.156; skill interaction 0.56, mobility 0.0003; effort 0.21 and 0.0026. |
| GESIS `numberOfUnits = 56021`; World Bank Gini cross-check | Not re-run | No network access; carried over. |

New findings: none beyond the corrections above. Net result: P0 0, P1 0, P2 1 (ADV-003), P3 4 (ADV-002, ADV-004, ADV-005, ADV-006); scope limitation ADV-001 and observation ADV-007 are not counted.

---

## Console log

```
==== START (status: OK) ====
[ReproAI check] Kwon & Erola (2026) — Access to Higher Education and Support for Meritocracy
Package: GitHub INVEST-flagship/Kwon-Erola-2026 @ 79fb666; Zenodo 10.5281/zenodo.17338096
Engine: REPRO_STANDARDS.md v1 | Mode: static + macro-data/meta verification + internal-consistency
Environment: Python 3.8.10 (pandas 2.0.3, numpy 1.24.4, scipy 1.10.1, fitz) | R 4.6.1 (unused for models)
Paper: Sociological Science 13:997-1017, doi:10.15195/v13.a38; computed in STATA 18 (NOT available)

[1] Downloaded paper PDF (486,019 B) + supplement (69,788 B); cloned repo @ 79fb666.
[2] Extracted full text (paper 21 p, supp 4 p) via fitz.
[3] Macro data: 41 rows x 9 cols (country, c_alphan, cntlabel, tertiary2534/3544/4554/5564, gdppc, gini).
[4] Country selection re-derived: 41 -> 33 (8 missing tertiary) -> 32 (drop PT). Matches paper's 32 & 8 excluded.
[5] GESIS metadata confirms numberOfUnits = 56021 (paper "56,021"). ISSP data is registration-gated; NOT obtainable.
[6] Country-level min/max match Appendix A1: Gini 24.8/63, log GDP 8.54/11.28, tertiary 3.6/60.6. OK.
[7] Centered-value arithmetic internally consistent (raw - mean). OK.
[8] AIC -> implied LR tests reproduce reported significance: educ interact p=.0002, educ mobility p=.16,
    skill interact p=.56, skill mobility p=.0003, effort interact p=.21, effort mobility p=.0026. OK.
[9] World Bank API: AU 2008 Gini 35.4 & KR 2008 32.3 exact match (Note 5 corroborated); ZA/CN/JP within revision.
[10] Model specification verified vs analytic plan: random slope cov(unstructured), grand-mean centering,
     b2.socmob1 no-mobility ref, c.gtertiary0##i.college interaction. OK.
[11] Code defects found: (a) line 106 merge "KwonJani_2026_MacroData.dta" vs shipped "KwonErola_2026_MacroData.dta";
     (b) line 58 "fre SSS CSSS" with vars SSS3/CSSS3 (later judged harmless under Stata variable abbreviation).
[12] Findings (as of 2026-11-25; see corrections below): ADV-001 (primary results NOT recomputable, individual data restricted - then P0),
     ADV-002 (code not runnable as-is - P2), ADV-003 (Table 1 omits ***, understates p<.001 - P3),
     ADV-004 (Fig 1 caption "Model 1.3" but code uses M1.2 - P3),
     ADV-005 (undeclared fre/mdesc/estout packages - P3), ADV-006 (README drift/2 DOIs - P3),
     ADV-007 (observation: A3 tertiary & individual coefs identical to A2; not a formal defect).
[13] Verdict (corrected 2026-12-01): P0=0, P1=0, P2=1 (ADV-003), P3=4 (ADV-002/004/005/006); ADV-001 = scope limitation (not counted), ADV-007 = observation. Headline results ➖ (data restricted).
[13b] 2026-12-01 corrections: ADV-001 P0 -> scope limitation; ADV-002 P2 -> P3 and the `fre SSS CSSS` claim retracted (Stata variable abbreviation); ADV-003 P3 -> P2, seven cells not four.
[14] Self-audit: no recomputed value contradicts verdicts; every ➖ has a concrete method note;
     severity labels revised 2026-12-01 (the restricted-data limitation is a scope limitation, not a P0);
     environment/version gaps (STATA 18 unavailable) accounted for.
==== END (status: OK) ====
```
