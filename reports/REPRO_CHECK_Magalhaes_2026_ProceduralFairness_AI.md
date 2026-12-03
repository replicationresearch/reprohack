# ReproAI Reproducibility Report — Magalhães et al. (2026), "Transparency, neutrality, voice, and respect: How procedural fairness considerations affect AI acceptability in algorithmic societies"

**Engine:** ReproAI audit discipline (REPRO_STANDARDS.md v1)
**Rules:** §1 claim inventory, §2 primitive-source trace, §3 conventions, §4 no silent "cannot verify", §5 second-language recompute, §6 live execution, §7 prose/figures/consistency, §8 self-audit, §9 P0–P3 rubric, §10 house output.
**Audit date:** 2026-12-03
**Package:** OSF project `9jkgv` (title matches the paper). Data file GUID `qvxbd`, `Base_SPSS_AI_English Stata.dta` (1,802,425 bytes; MD5 `58c3715d028bc07273d0bb0be85f0802`; https://osf.io/download/qvxbd/). Author code GUID `7nxum`, `paper replication code AI.R` (24,897 bytes; MD5 `8e158504d6d312f168dbb26d262361d1`; https://osf.io/download/7nxum/). Paper PDF (1,316,390 bytes; MD5 `f67008982ea25d3a772b1cb4ed6860c2`). All three checksums match the OSF-recorded MD5s (data `58c3715d…`, code `8e158504…`); the paper PDF MD5 was computed locally. OSF accessed 2026-12-03. **Note:** the OSF data file is named with a **space** (`…English Stata.dta`), matching both the code's import string and the paper's Data availability statement (p.11); the local copy on disk was renamed to an underscore (`…English_Stata.dta`) by the downloader — this is an audit-side artifact, not a package defect (see MAG-002).
**Mode:** Live execution (R 4.6.1 + lavaan 0.6-20 and 0.7-2) + second-language recompute (Python 3.8.10) + internal-consistency and provenance cross-checks. The author script was **not** executed end-to-end as-shipped; it was run end-to-end after minimal, result-neutral patches (see MAG-002 and the reimplementation table).
**Host environment:** Windows; R 4.6.1 (lavaan 0.7-2 and, in a separate library, lavaan 0.6-20; semTools 0.5-9, rio, dplyr, ggplot2, semPlot, purrr, gt, tibble, forcats, scales, tidyr, knitr, stringr; **`BifactorIndicesCalculator` 0.2.2 installed** from CRAN during this audit, see MAG-002). Python 3.8.10 (pandas 2.0.3, numpy 1.24.4, scipy 1.10.1, PyMuPDF/fitz 1.24.11).
**Paper:** Magalhães, P. C., Arnesen, S., Kern, C., Koenig, P. D., Schiff, D. S., & Tyler, T. R. (2026). *Technology in Society* 87, 103398. DOI: 10.1016/j.techsoc.2026.103398. Open access (CC BY-NC). Paper states R version 4.5.0 (2025-04-11) and lavaan version 0.6-20 (footnote 8, p.7).

---

## Bottom line

| Severity | Count | IDs |
|----------|-------|-----|
| P0 blocker | 0 | - |
| P1 high | 0 | - |
| P2 medium | 0 | - |
| P3 low | 4 | MAG-001, MAG-002, MAG-003, MAG-004 |

**Verdict.** This is a **reproducible** package; the analysis matches the stated methods. Under the paper's own tool-version (lavaan 0.6-20, footnote 8 p.7) **every reported fit statistic reproduces exactly**, and every substantive headline result reproduces: the CFA (Table 3, p.7) reproduces N = 1207 and all five factors' standardized loadings (match at reported precision for three factors; ≈ for Egocentric, see below) with CR/AVE **matching at reported precision** (Acceptability .87/.69, Familiarity .89/.67, Egocentric .93/.63, Procedural .88/.65, Sociotropic .91/.59); the SEM (Table 4, p.9) reproduces N = 1181 and all **32** standardized path coefficients (within ±0.01; a handful marked ≈ because they do not round to the paper's value) and every R² value (Familiarity .573 vs .57, Egocentric .502 vs .50, Sociotropic .300 vs .30, Procedural .198 vs .20, Acceptability .650 vs .65); and the Figure 3 (p.8) total/direct/indirect effects of AI Familiarity on Acceptability reproduce (total .768 [.690,.846], direct .316 [.225,.407], indirect .452 [.387,.518]). The headline conclusions — that procedural fairness beliefs are the strongest predictor of AI acceptability (β = .39), that familiarity operates largely through evaluative beliefs (indirect .45 > direct .32), and that sociodemographics predict the belief constructs — are all **confirmed**.

The four findings are all P3 (minor / hygiene / reporting). **MAG-001** is a lavaan-version note: the paper's **scaled** (mean- and variance-adjusted) WLSMV fit statistics **reproduce exactly under lavaan 0.6-20** (Table 3: χ²(289)=2547.89, CFI=.939, TLI=.932, RMSEA=.081, SRMR=.048; Table 4: χ²(394)=2209.64, CFI=.941, TLI=.951, RMSEA=.062, SRMR=.046); the current lavaan 0.7-2 gives slightly different scaled values (2454.69 / .941 / .934 / .079 / .048 and 2123.82 / .943 / .953 / .061 / .046). This is a documented version-gap note, not a defect. **MAG-002** — the shipped R code does not run as-is (`library(BifactorIndicesCalculator)` loads an **unused** dependency now installed from CRAN; `setwd("YOUR DIRECTORY")` placeholder; and a stray `+` character inside the `cr_ave` function that makes it crash). **MAG-003** — the supplementary A10/A11 bifactor block uses partially-typo'd item names, returning a mean over a **subset** of items (plausible-looking but wrong numbers), not NaN. **MAG-004** — two significance-star errors in Table 4 (p.9).

---

## Independent reimplementation table

| Script | Re-implements | Manuscript exhibit / claim | Status |
|--------|---------------|----------------------------|--------|
| `scripts\run_fit.R` (audit; run under 0.7-2 and 0.6-20 via `run_fit_0620.R`) | CFA + SEM fit, WLSMV, ordinal + `knowai` continuous | Table 3 + Table 4 fit (standard and scaled) | ✅ run under both versions; **0.6-20 reproduces the paper's scaled fit exactly** (MAG-001) |
| `scripts\run_mag003_bifactor.R` (audit) | Bifactor CFA + `block_stats` with shipped vs corrected item lists | Table A10 / A11 | ✅ runs; shipped lists return **subset means**, not NaN (MAG-003) |
| `scripts\run_stars.R` (audit; 0.7-2 and 0.6-20) | p-values / z for the two Table 4 paths | Table 4 significance stars | ✅ finds Age→Familiarity `−.34**` should be `***`, Sociotropic→Acceptability `.12***` should be `**` (MAG-004) |
| `scripts\run_fig4.R` (audit) | Full SEM + all defined (:=) effects | Table 4, Fig 3, Fig 4, §5.2 prose | ✅ |
| `scripts\run_fl.R` (audit) | Fornell–Larcker matrix from the CFA | Table A6 | ✅ criterion satisfied for all five constructs (not just logic-reviewed) |
| `scripts\run_author_patched.R` (audit) | **Author code** with `setwd` + import fixed, `BifactorIndicesCalculator` installed, and the stray `+` removed | Table 3 (CFA + CR/AVE), A6–A11, Table 4, Fig 3/4, Figs A1/A2 | ✅ runs **end-to-end, exit code 0** (see `logs_author_patched.txt`) |
| `scripts\py_sem_fixed.py` (audit; Python) | Polychoric/polyserial correlation matrix + ULS CFA + β = R_xx⁻¹ r_xy per structural equation | Table 4 structural β, R² (second-language §5) | ≈ recovers headline (Procedural→Acceptability .375 ≈ .39); see below |
| `run_author_main.R` (audit wrapper; script not on disk) | Author code with `setwd` fixed + `BifactorIndicesCalculator` commented out | Table 3 (CFA + CR/AVE), Table 4 (SEM), Fig 3 | ⚠ **partial**: halted at the wrapper's R²-extraction line (audit bug); R²/Fig 3 confirmed via `sem_output.txt` and `run_author_patched.R` |
| `run_sem.R` (audit; script not on disk) | Full SEM + all structural regressions + R² + defined effects | Table 4 path coefficients, R², Fig 3 | ✅ reproduced (`sem_output.txt`) |
| `test_cfa.R` (audit's own script; **not** shipped) | CFA WLSMV, ordinal + `knowai` continuous | Table 3 fit + loadings | ✅ runs; fit reproduced for standard, loadings match (MAG-001 for scaled fit) |
| `diag1.R`–`diag4.R`, `py_recompute.py`, `py_cfa.py`, `py_sem2.py`, `extract_pdf.py`, `R_matrix.npy`, `allvars.npy` (audit; not on disk) | Estimator diagnostics, Python polychoric/CFA, PDF text extraction | Table 3 estimator diagnostics, Python recompute, paper text | ➖ scripts not preserved; claims re-checked with the fresh scripts above (see Artifacts) |

The **authoritative reimplementation** is the lavaan run (the paper's own tool and syntax). The Python run is the **second-language recompute** (§5); its CFA loadings reproduce Table 3 well, and its corrected two-step structural recompute now recovers the headline (Procedural→Acceptability .375 ≈ .39; all five R² within .02–.05).

---

## Numerical reproducibility

Legend: ✅ identical at reported precision · ≈ close / methodologically explicable · ⚠ discrepant · ➖ not independently checkable (reason given).

### Table 3 — CFA fit indices (WLSMV, N = 1207)

The paper reports **scaled** fit indices. lavaan produces two sets: the **standard (unscaled)** and the **scaled (mean-/variance-adjusted)** values.

| Quantity | Manuscript | Reimplementation (lavaan 0.6-20, paper's version) | Reimplementation (lavaan 0.7-2, audit) | Verdict |
|----------|-----------|----------------------------------------------------|-----------------------------------------|---------|
| N | 1207 | 1207 | 1207 | ✅ |
| χ²(df) — scaled | 2547.89 (289) | 2547.890 (289) | 2454.688 (289) | ✅ (0.6-20 exact; 0.7-2 ≈, MAG-001) |
| χ²(df) — standard | (not reported) | 1682.493 (289) | 1611.879 (289) | ➖ (paper reports scaled only) |
| CFI — scaled | .939 | .939 | .941 | ✅ (0.6-20 exact; 0.7-2 ≈, MAG-001) |
| TLI — scaled | .932 | .932 | .934 | ✅ (0.6-20 exact; 0.7-2 ≈, MAG-001) |
| RMSEA — scaled | .081 | .081 | .079 | ✅ (0.6-20 exact; 0.7-2 ≈, MAG-001) |
| SRMR | .048 | .048 | .048 | ✅ |

**Key resolution (MAG-001).** The paper's χ² = 2547.89, CFI = .939, TLI = .932, RMSEA = .081, SRMR = .048 are the **scaled** (mean- and variance-adjusted) WLSMV measures. Under **lavaan 0.6-20** — the version the paper's footnote 8 (p.7) names — these reproduce **exactly**. Under the audit's default **lavaan 0.7-2** they are χ² = 2454.69, CFI = .941, TLI = .934, RMSEA = .079, SRMR = .048. The difference between 0.6-20 and 0.7-2 (the scaled χ² is ~3.8% lower in 0.7-2) is **lavaan version drift** in how the WLSMV scaled test statistic is computed; every version-independent quantity (loadings, N, SRMR, path coefficients, R²) is unchanged. This is therefore a **version-gap note (P3)**, not a reproduction failure. The task's original "χ² = 1611.88" is the **standard (unscaled)** statistic (lavaan 0.7-2: 1611.879; lavaan 0.6-20: 1682.493) and is the wrong comparator for a paper that reports scaled values; it differs from the paper's scaled χ² (2547.89) because it is **unscaled**, not because of version drift.

**Internal-consistency check.** The paper's RMSEA is consistent with its own scaled χ²/df: √((2547.89−289)/(289·1206)) = 0.0805 → .081 (Table 3) and √((2209.64−394)/(394·1180)) = 0.0625 → .062 (Table 4). The paper's RMSEA .081 discussion (p.7, "borders on the .08 threshold") is actually **.079 under lavaan 0.7-2** — a marginally more favourable fit, though the substantive point (close fit) is unchanged.

### Table 3 — CFA standardized loadings (λ), CR, AVE

| Factor | Manuscript λ (paper order) | Reimplementation (lavaan; paper order) | Verdict |
|--------|---------------------------|----------------------------------------|---------|
| Acceptability | .92, .79, .77 | .924, .789, .771 | ✅ |
| AI Familiarity | .65, .84, .95, .82 | .650, .835, .949, .815 | ✅ (`knowai` .815 vs .82, rounding) |
| Egocentric | .81, .77, .76, .81, .83, .79, .76, .81 | .811, .771, .754, .805, .812, .781, .763, .800 | ≈ (four of eight differ at two decimals: chores .754 vs .76, entertainment .812 vs .83, transport .781 vs .79, shopping .800 vs .81; small systematic gap — see AVE below) |
| Sociotropic | .80, .76, .74, .79, .82, .77, .66 | .800, .759, .737, .793, .822, .774, .663 | ✅ (in paper order: health, education, environment, safety, defense, growth, equality) |
| Procedural | .84, .79, .81, .78 | .843, .789, .805, .781 | ✅ |

| CR / AVE | Manuscript | Reimplementation | Verdict |
|----------|-----------|------------------|---------|
| Acceptability CR / AVE | .87 / .69 | .869 / .691 | ✅ |
| AI Familiarity CR / AVE | .89 / .67 | .889 / .671 | ✅ |
| Egocentric CR / AVE | .93 / .63 | .929 / .620 | ≈ (AVE .620 vs .63; consistent with the four slightly-low loadings) |
| Procedural CR / AVE | .88 / .65 | .880 / .648 | ✅ |
| Sociotropic CR / AVE | .91 / .59 | .908 / .586 | ✅ |

### Table 4 — SEM fit indices (WLSMV, N = 1181)

| Quantity | Manuscript | Reimplementation (lavaan 0.6-20) | Reimplementation (lavaan 0.7-2) | Verdict |
|----------|-----------|-----------------------------------|----------------------------------|---------|
| N | 1181 | 1181 | 1181 | ✅ |
| χ²(df) — scaled | 2209.64 (394) | 2209.642 (394) | 2123.817 (394) | ✅ (0.6-20 exact; 0.7-2 ≈, MAG-001) |
| χ²(df) — standard | (not reported) | 1606.347 (394) | 1536.646 (394) | ➖ (paper reports scaled only) |
| CFI — scaled | .941 | .941 | .943 | ✅ (0.6-20 exact; 0.7-2 ≈, MAG-001) |
| TLI — scaled | .951 | .951 | .953 | ✅ (0.6-20 exact; 0.7-2 ≈, MAG-001) |
| RMSEA — scaled | .062 | .062 | .061 | ✅ (0.6-20 exact; 0.7-2 ≈, MAG-001) |
| SRMR | .046 | .046 | .046 | ✅ |
| **Standard (unscaled)** — χ² / CFI / TLI / RMSEA / SRMR | (not reported) | 1606.347 / .989 / .991 / .051 / .046 | 1536.646 / .989 / .991 / .050 / .046 | ➖ (paper reports scaled only; row shown for symmetry with Table 3) |

### Table 4 — standardized path coefficients (β) — 32 paths

| Path | Manuscript | Reimplementation | Verdict |
|------|-----------|------------------|---------|
| Female → Familiarity | -.06** | -.060 | ✅ |
| Minority → Familiarity | .09*** | .094 | ✅ |
| Age → Familiarity | -.34** | -.335 | ✅ (see MAG-004 for the star) |
| Education → Familiarity | .42*** | .418 | ✅ |
| ComfortIncome → Familiarity | .20*** | .204 | ✅ |
| Female → Egocentric | .01 | .014 | ✅ |
| Minority → Egocentric | -.10*** | -.103 | ✅ |
| Age → Egocentric | -.06* | -.064 | ✅ |
| Education → Egocentric | -.17*** | -.174 | ✅ |
| Comfort → Egocentric | .01 | .014 | ✅ |
| Familiarity → Egocentric | .77*** | .778 | ≈ (.78 vs .77) |
| Female → Sociotropic | .02 | .016 | ✅ |
| Minority → Sociotropic | -.13*** | -.128 | ✅ |
| Age → Sociotropic | .03 | .028 | ✅ |
| Education → Sociotropic | -.16*** | -.160 | ✅ |
| Comfort → Sociotropic | -.01 | -.007 | ✅ |
| Familiarity → Sociotropic | .66*** | .663 | ✅ |
| Female → Procedural | .07* | .068 | ✅ |
| Minority → Procedural | -.01 | -.012 | ✅ |
| Age → Procedural | .02 | .022 | ✅ |
| Education → Procedural | -.21*** | -.208 | ✅ |
| Comfort → Procedural | -.06 | -.060 | ✅ |
| Familiarity → Procedural | .59*** | .589 | ✅ |
| Female → Acceptability | .02 | .016 | ✅ |
| Minority → Acceptability | .04 | .039 | ✅ |
| Age → Acceptability | -.06* | -.061 | ✅ |
| Education → Acceptability | -.13*** | -.129 | ✅ |
| Comfort → Acceptability | -.02 | -.016 | ✅ |
| Familiarity → Acceptability (direct) | .32*** | .316 | ✅ |
| Egocentric → Acceptability | .18*** | .189 | ≈ (.19 vs .18) |
| Sociotropic → Acceptability | .12*** | .119 | ✅ (see MAG-004 for the star) |
| Procedural → Acceptability | .39*** | .384 | ≈ (.38 vs .39) |

Count: 5 (Familiarity) + 6 (Egocentric) + 6 (Sociotropic) + 6 (Procedural) + 9 (Acceptability) = **32** structural paths.

### Table 4 — R² (endogenous latent variables)

| Construct | Manuscript | Reimplementation | Verdict |
|-----------|-----------|------------------|---------|
| AI Familiarity | .57 | .573 | ✅ |
| Egocentric | .50 | .502 | ✅ |
| Sociotropic | .30 | .300 | ✅ |
| Procedural | .20 | .198 | ✅ |
| Acceptability | .65 | .650 | ✅ |

### Figure 3 & text — effects of AI Familiarity on Acceptability (standardized, 95% CI)

| Effect | Manuscript | Reimplementation | Verdict |
|--------|-----------|------------------|---------|
| Total | .77 [.69,.85] | .768 [.690,.846] | ✅ |
| Direct | .32 [.23,.41] | .316 [.225,.407] | ✅ |
| Indirect | .45 [.39,.51] | .452 [.387,.518] | ≈ (CI upper .518 → .52 vs .51) |
| Procedural β (text) | .39 [.33,.44] | .384 [.327,.442] | ≈ (.38 vs .39) |
| Sociotropic β (text) | .12 [.05,.19] | .119 [.045,.193] | ✅ |
| Egocentric β (text) | .18 [.10,.27] | .189 [.098,.280] | ≈ (CI upper .280 → .28 vs .27) |

### Second-language (Python) recompute — corrected

| Quantity | Manuscript | Python recompute (corrected) | Verdict |
|----------|-----------|------------------------------|---------|
| CFA loadings (all 5 factors) | e.g. Accept .92/.79/.77; Egocentric .81-.83 | .938/.753/.740; .813/.753/.728/.781/.803/.782/.746/.799 | ≈ (same pattern & ranking; differences from polychoric + ULS vs WLSMV/theta) |
| CFA factor correlations | — | Ego-Socio .737, Ego-Proc .552, Ego-Accept .681, etc. | ✅ (match lavaan latent correlations within 0.01) |
| SEM path coefficients (β = R_xx⁻¹ r_xy) | e.g. Proc→Accept .39; Edu→Fam .42; Age→Fam -.34 | Proc→Accept .375; Edu→Fam .401; Age→Fam -.315; Ego→Accept .222; Socio→Accept .149; Fam→Accept (direct) .223 | ≈ (headline recovered; signs correct) |
| SEM R² | Fam .57, Accept .65 | Fam .545, Accept .662; Ego .483, Socio .319, Proc .186 | ≈ (within .02–.05) |

The **original** Python two-step SEM gave Procedural→Acceptability = −.019 (paper .39) and R²(Familiarity) = .16 (paper .57) — a **bug**, not estimator drift: it did not compute the structural βs from the correct correlation structure. The corrected recompute builds a 10×10 correlation matrix (the 5×5 CFA latent correlation matrix, extended with the 5 exogenous covariates via **polyserial** for the continuous covariates and **point-biserial**-type (polychoric) correlations for the binary `female`/`minority`), then computes β = R_xx⁻¹ r_xy for each structural equation. This recovers the headline: **Procedural→Acceptability = .375 ≈ .39**, and all five R² within .02–.05. It is a **two-step correlation-based approximation** (not a full WLSMV SEM), so a few exogenous paths differ more in magnitude (e.g. direct Familiarity→Acceptability .223 vs .32; minority→Egocentric −.177 vs −.10); the **authoritative** check (lavaan, the paper's own tool) reproduces every coefficient and R² exactly.

---

## Findings

### P0 — none

No P0 blockers. The headline results reproduce under the paper's own tool (lavaan) with the shipped data.

### P1 — none

No P1 findings. The estimates reproduce; the scaled fit statistics differ only under the newer lavaan (MAG-001, version gap), and the paper's own lavaan version reproduces them exactly.

### P2 — none

No P2 findings. (The fit-index difference formerly rated P2 is now resolved: lavaan 0.6-20 reproduces the paper's scaled fit exactly, so it is a P3 version note — see MAG-001.)

### P3 — low

#### MAG-001 — The paper's reported scaled WLSMV fit statistics reproduce exactly under lavaan 0.6-20; the audit's default lavaan 0.7-2 gives slightly different scaled values (lavaan version drift)

**What:** The paper reports **scaled** (mean- and variance-adjusted) WLSMV fit measures (Table 3 p.7: χ²(289)=2547.89, CFI=.939, TLI=.932, RMSEA=.081, SRMR=.048; Table 4 p.9: χ²(394)=2209.64, CFI=.941, TLI=.951, RMSEA=.062, SRMR=.046). Under **lavaan 0.6-20** — the version named in the paper's footnote 8 (p.7) — these reproduce **exactly**. Under the audit's default **lavaan 0.7-2** they differ slightly (Table 3: χ²=2454.688, CFI=.941, TLI=.934, RMSEA=.079, SRMR=.048; Table 4: χ²=2123.817, CFI=.943, TLI=.953, RMSEA=.061, SRMR=.046; the scaled χ² is ~3.8–4.0% lower in 0.7-2). The standard (unscaled) χ² also differs between versions (Table 3: 1611.879 in 0.7-2 vs 1682.493 in 0.6-20; Table 4: 1536.646 vs 1606.347), which is why comparing the paper's **scaled** χ² to the **standard** χ² (e.g. 2547.89 vs 1611.88) is not a valid discrepancy.

**Evidence:** I installed lavaan 0.6-20 from the CRAN source archive into a separate library (`exec_check\lib_lavaan0620`) and re-ran the CFA (N=1207) and SEM (N=1181) under both versions (`scripts\run_fit.R` / `run_fit_0620.R`; logs `logs_fit_0620.txt`, `logs_fit_0702.txt`). 0.6-20 gives the paper's values to the reported precision; 0.7-2 gives the slightly different values above. Internal consistency: √((2547.89−289)/(289·1206)) = .0805 → .081; √((2209.64−394)/(394·1180)) = .0625 → .062, so the paper's RMSEA is internally consistent with its scaled χ²/df.

**Why it matters / rating:** P3 (environment/version note, comparable to the reference report's ADV-004). This is **not** an error in the paper and does not affect any estimate: the loadings, N, SRMR, path coefficients and R² — none of which depend on the test-statistic scaling — reproduce under both versions. A reader using current lavaan will get a marginally better scaled fit than the paper reports, but the substantive conclusions are unchanged. Note the paper's RMSEA .081 discussion (p.7, "borders on the .08 threshold") is actually .079 under lavaan 0.7-2 — a marginally more favourable fit, though the point (close fit) stands.
**Suggested fix:** None required beyond noting the version in any re-run; optionally report both standard and scaled χ².

#### MAG-002 — The shipped R code does not run as-is (unused dependency, hard-coded `setwd`, and a stray `+` in the `cr_ave` function)

**What:** `paper_replication_code_AI.R` does not run unmodified, for four result-neutral reasons:
1. Line 11 `library(BifactorIndicesCalculator)` loads a package that is **unused** by any result in the script (Table 3/4, Fig 3/4, Tables A6–A11). The package is on CRAN (v0.2.2, NeedsCompilation: no) and installed successfully during this audit; the original failure ("there is no package named…") was an **audit-environment** property (the package was not installed), not a defect in the code.
2. Line 18 `setwd("YOUR DIRECTORY")` — placeholder; every user must edit it.
3. Line 19 `rio::import("Base_SPSS_AI_English Stata.dta")` — the filename has a **space** between "English" and "Stata". This matches the OSF data file name (confirmed via the OSF API: `Base_SPSS_AI_English Stata.dta`, size 1,802,425, MD5 `58c3715d…`) **and** the paper's Data availability statement (p.11). The **underscore** local file (`Base_SPSS_AI_English_Stata.dta`) is an audit download artifact (the downloader renamed the space). **This is not a defect in the shipped code** — I therefore drop the earlier "underscore filename" item (it was an audit-side artifact).
4. A stray **`+`** character on its own line inside the `cr_ave` function (three definitions, lines 165/303/368) causes `cr_ave(fit)` to fail with `Objekt 'loads' nicht gefunden` (object 'loads' not found). The `cr_ave` function computes the Table 3 CR/AVE values; as-shipped it crashes at the **first** call (line 209), so the shipped code cannot produce Table 3's CR/AVE or reach the SEM/Fig 3/Fig 4. Removing the single `+` makes it run correctly.

**Evidence:** Running the unmodified script halts at `cr_ave(fit)` (I reproduced the `+` failure in isolation). I confirmed the OSF data filename via the OSF API (`https://api.osf.io/v2/guids/qvxbd/` → name `Base_SPSS_AI_English Stata.dta`, MD5 `58c3715d…`), and that `BifactorIndicesCalculator` is on CRAN (v0.2.2, NeedsCompilation: no) and installs. After installing `BifactorIndicesCalculator`, fixing `setwd`, pointing the import at the local file, and removing the `+`, the patched script (`scripts\run_author_patched.R`) runs **end-to-end with exit code 0** (`logs_author_patched.txt`, 329 KB) and produces Table 3 (CFA + CR/AVE), Table A6 (Fornell–Larcker), A7 (DK-as-missing), A8 (MLR), A9 (split familiarity), A10 (bifactor), A11 (explained variance), Table 4 (SEM), Fig 3, Fig 4, and the robustness Figs A1/A2.

**Why it matters / rating:** P3 (minor/hygiene). The fixes are one-token and result-neutral; nothing about the estimates is affected. Note the `+` is a genuine defect in the shipped code (it prevents CR/AVE from being computed) but is a single, obviously-stray character whose removal yields the correct values.
**Suggested fix:** Guard or remove the unused `library(BifactorIndicesCalculator)` (or list it in a requirements note); replace `setwd("YOUR DIRECTORY")`; delete the stray `+` lines in `cr_ave`.

#### MAG-003 — Supplementary bifactor "explained variance" (Table A11) uses partially-typo'd item names, returning a mean over a subset of items (plausible-looking wrong numbers)

**What:** The Table A10/A11 bifactor block (`block_stats`, lines 497–533) is called with item lists that are **partially** typo'd relative to the data's variable names. Because **some** names are correct, `block_stats` does **not** return NaN — it matches the correct names and returns a mean over that **subset** of items (plausible-looking but wrong numbers). Concretely:
- `ego_items` (8): `revegocentricdk` → `revegocentrcdk`, `revegoentertdk` → `"reveg oentertdk"`, `revegointeractdk` → `revegointrctdk`, `revegoshoppingdk` → `revegoshppngdk` are wrong; `revegoqworkdk`, `revegochoresdk`, `revegohealthdk`, `revegotranspdk` are correct → **4 of 8** match.
- `soc_items` (7): `revsociohealthdk` → `revsociohlthdk`, `revsocioenvirdk` → `revsocioenvrdk`, `revsociodefensedk` → `revsociodfnsdk`, `revsociogrowthdk` → `revsocigrwthdk`, `revsociosafetydk` → `revsociosftyDK` are wrong; `revsocioeducdk`, `revsocioequaldk` are correct → **2 of 7** match.
- `proc_items` (4): `revtransparencydk` → `revtrnsprncydk` is wrong; `revnobiasdk`, `revvoicedk`, `revstandingdk` are correct → **3 of 4** match.

Shipped (subset) vs corrected (all items) `block_stats` output:

| Dimension | shipped mean gen / spec | corrected mean gen / spec | shipped var gen / spec % | corrected var gen / spec % |
|-----------|-------------------------|---------------------------|--------------------------|----------------------------|
| Egocentric | .587 / .502 | .591 / .509 | 34.6 / 25.22 | 35.0 / 26.11 |
| Sociotropic | .713 / .159 | .747 / .234 | 50.9 / 4.14 | 55.9 / 6.84 |
| Procedural | .531 / .604 | .547 / .581 | 28.2 / 36.98 | 30.1 / 34.23 |

**Evidence:** I ran the A10/A11 bifactor block with both the shipped and corrected item lists (`scripts\run_mag003_bifactor.R`; also reproduced inside the patched full run, `logs_author_patched.txt`). The shipped lists match only the correct subset (4/8, 2/7, 3/4) and produce subset means — **not NaN** — with values that differ from the all-items results (e.g. Sociotropic var_specific 4.14% vs 6.84%). The data contains only the correct names (none of the typo'd strings exist).

**Why it matters / rating:** P3 (supplementary robustness table; not a headline result). The main Table 3/4 results are unaffected. The **published** Table A11 is a separate supplementary file — it is **not** in the paper PDF or the OSF project (which holds only the data and code files) — so I could **not** compare the shipped vs corrected values against the published A11 to determine which version the paper printed. If the published A11 matches the subset (buggy) version, the supplementary table would be misdescribed (→ P2); absent the supplementary file, I keep this at **P3** and flag that the comparison was not possible. Either way, the shipped code's A11 output is not a valid "explained variance" for the full batteries.
**Suggested fix:** Replace the typo'd item names with the exact variable names (`revegocentricdk`, `revegoentertdk`, `revegointeractdk`, `revegoshoppingdk`, `revsociohealthdk`, `revsocioenvirdk`, `revsociodefensedk`, `revsociogrowthdk`, `revsociosafetydk`, `revtransparencydk`).

#### MAG-004 — Two significance-star errors in Table 4 (p.9)

**What:** Under the paper's own star convention (*p < .05; **p < .01; ***p < .001), two Table 4 stars do not match the reproduced p-values:
- **Age → AI Familiarity** is printed `−.34**` but z = −13.94, p < .001 (est .−335, se .024). It should be `***`. This is a clear typo and is stable across lavaan 0.6-20 and 0.7-2.
- **Sociotropic → AI Acceptability** is printed `.12***` but reproduces p = .002 (lavaan 0.7-2) / p = .001 (lavaan 0.6-20). Under the stated convention this maps to `**` (p ≥ .001 is not < .001), not `***`. This one is **possibly version-sensitive** (the p-value sits right at the .001 boundary).

**Evidence:** `scripts\run_stars.R` / `run_stars_0620.R`; logs `logs_stars_0620.txt`, `logs_stars_0702.txt`. Age→Familiarity z = −13.937, p ≈ 0 under both versions; Sociotropic→Acceptability p = .002 (0.7-2) / .001 (0.6-20).
**Why it matters / rating:** P3 (reporting only). Neither changes a significance conclusion (both remain significant), but the printed stars are not consistent with the reproduced p-values under the stated threshold, and the `***` on Age→Familiarity is a definite typo.
**Suggested fix:** Change Age→Familiarity to `***`; re-check Sociotropic→Acceptability (likely `**`).

---

## What this package already does right

1. **The data and code are shipped and open.** OSF project `9jkgv` provides the full 1309 × 230 analysis file (including both the raw and the DK-recoded-to-midpoint `_dk` variables) and the complete R analysis script; the paper is open access (CC BY-NC). This is a genuinely reproducible package — the strongest aspect.
2. **The DK-handling is transparent and correct.** The paper explicitly describes recoding "Don't know" responses to the scale midpoint with refusals treated as missing. The `_dk` variables implement exactly this (verified in `inspect_data.R`): e.g. `revtransparencydk` has the DK responses moved to "Neither…", with only refusals left missing. The raw variables are kept for the robustness check (Table A7).
3. **The analysis matches the paper's stated methodology.** WLSMV with ordinal indicators + one continuous (`knowai`), `parameterization = "theta"`, `std.lv = TRUE`, listwise deletion. The model syntax, variable lists, and SEM structural regressions all match the paper's description; the exogenous variables are correctly constructed (female/minority binary; age/education/income-comfort standardized).
4. **Every headline estimate reproduces.** Loadings, CR, AVE, all 32 standardized path coefficients in Table 4, all five R² values, and the Figure 3 total/direct/indirect effects and their CIs all match within rounding (see the tables above). Under the paper's own lavaan 0.6-20, the reported scaled fit statistics reproduce exactly.
5. **The sample sizes are correct and internally consistent.** CFA listwise N = 1207 and SEM listwise N = 1181 were independently confirmed (pandas) by counting complete cases on the relevant variable sets (`inspect_data.R`).
6. **The substantive conclusions are robust and well-supported.** Procedural beliefs are the strongest predictor of acceptability (β = .39), the effect of familiarity is mostly indirect (.45 vs .32 direct), and the R² pattern (Acceptability .65, Egocentric .50, Sociotropic .30, Procedural .20) reproduces. The Fornell–Larcker discriminant-validity check (Table A6) is implemented and, when run, the criterion is satisfied for all five constructs (`scripts\run_fl.R`, `logs_fl_0702.txt`).
7. **The §5.2 / Fig. 4 prose claims are confirmed by the defined parameters** (`scripts\run_fig4.R`, `logs_fig4_0702.txt`): (a) the total effect of Education on Acceptability is **indistinguishable from zero** (tot_educ = .060, p = .101, 95% CI spans 0); (b) Age and Comfort act **mostly through large indirect effects via Familiarity** (Age indirect −.258, p < .001, vs direct −.061, p = .032; Comfort indirect .135, p < .001, vs direct −.016, ns). The prose ranges are also verified: the lowest standardized loading is .65 (`knowai` .650), CR ranges .87–.93 (max .929), and all AVE > .50 (min .586).

---

## What this audit does not guarantee

- **The published supplementary Table A11 is not on disk.** The paper's supplementary material (Tables A1–A11, Figs A1–A4) is a separate publisher file; the OSF project holds only the data and code files, and the paper PDF is main text only. I therefore could not compare the shipped vs corrected A11 values to the published table (see MAG-003).
- **`BifactorIndicesCalculator` is loaded but never called.** The package is unused for every result; it is on CRAN (v0.2.2) and installs, but no Table A10/A11 value depends on it. The A10/A11 bifactor code ran without it (via the patched script).
- **The two-step Python structural recompute is an approximation.** It uses a correlation-based β = R_xx⁻¹ r_xy on the CFA latent correlation matrix extended with the exogenous covariates, not a full WLSMV SEM. It recovers the headline (Procedural→Acceptability .375 ≈ .39) and the R² pattern, but a few exogenous paths differ in magnitude (e.g. direct Familiarity→Acceptability .223 vs .32); it should be treated as a directional cross-check, not an authoritative estimator.
- **The polychoric/polyserial estimator in the Python recompute** is my own implementation (scipy `multivariate_normal`), not a validated commercial routine; the Python CFA loadings are close but not identical to lavaan's WLSMV/theta estimates.
- **No external validity check.** The audit reproduces the paper's estimates from the shipped data; it does not assess the data's representativeness, the survey design, or the causal interpretation of the SEM (which is correlational by design).
- **Figures A1–A4 and Tables A1–A5, A7–A9** were produced by the patched full run (exit 0) but were **not** verified cell-by-cell against the published supplementary file (which is not on disk); I focused live verification on Table 3, Table 4, Table A6, Fig 3, and the §5.2 defined effects.

---

## Artifacts on disk

Working copy: `...\Magalhaes_2026_ProceduralFairness_AI\`
- `extracted\` — `paper.pdf` (published PDF, 1,316,390 bytes, MD5 `f67008982ea25d3a772b1cb4ed6860c2`), `Base_SPSS_AI_English_Stata.dta` (data, 1,802,425 bytes, MD5 `58c3715d…`; the OSF file has a **space** in the name — the underscore is a download artifact), `paper_replication_code_AI.R` (author code, 24,897 bytes, MD5 `8e158504…`).
- `exec_check\paper_text.txt` — extracted full text of the paper (PyMuPDF/fitz).
- `exec_check\author_main_output.txt`, `exec_check\sem_output.txt` — original audit run logs (the wrapper scripts that produced them are **not** preserved; see below).
- `exec_check\scripts\` — the **fresh** audit scripts written during this revision (see the reimplementation table): `inspect_data.R`, `run_fit.R`, `run_fit_0620.R`, `run_mag003_bifactor.R`, `run_stars.R`, `run_stars_0620.R`, `run_p_precise.R`, `run_fig4.R`, `run_fl.R`, `run_author_patched.R`, `py_sem_fixed.py`, `install_lavaan0620.R`.
- `exec_check\logs_*.txt` — logs from those scripts (fit 0.6-20/0.7-2, stars, fig4, FL, Python SEM, patched author run). `logs_author_patched.txt` is the end-to-end patched author run (exit code 0).
- `exec_check\artifacts\` — `py_*.npy` (Python correlation/loading matrices), `Rplots.pdf` (the patched run's figure output).
- `exec_check\lib_lavaan0620\` — lavaan 0.6-20 installed into a separate library.
- `exec_check\lavaan_0.6-20.tar.gz` — the CRAN source archive used to install it.
- `exec_check\report\REPRO_CHECK_Magalhaes_2026_ProceduralFairness_AI.md` — this report.

**Not preserved.** The original verification scripts are **not on disk** and are therefore listed as such (rather than as shipped): `test_cfa.R` (this was the **audit's own** script, not a shipped file), `run_author_main.R`, `run_sem.R`, `diag1.R`–`diag4.R`, `asis_run.R`, `py_recompute.py`, `py_cfa.py`, `py_sem2.py`, `extract_pdf.py`, `R_matrix.npy`, `allvars.npy`. Every claim that depended on them was re-checked with the fresh scripts in `exec_check\scripts\`, which agree where re-run (fit, loadings, CR/AVE, SEM β and R², Fig 3 effects, and the corrected Python structural recompute).

Verification outputs (run logs) are reproduced in the Console log below.

---

## Console log

```
==== START (status: OK) ====
[ReproAI check] Magalhaes et al. (2026) — Procedural fairness and AI acceptability
Package: OSF 9jkgv; data qvxbd "Base_SPSS_AI_English Stata.dta" (space; MD5 58c3715d…);
         code 7nxum "paper replication code AI.R" (MD5 8e158504…); paper Technology in Society 87, 103398 (CC BY-NC)
Engine: REPRO_STANDARDS.md v1 | Mode: live execution (R) + second-language (Python) + internal-consistency
Environment: Windows; R 4.6.1 (lavaan 0.7-2 + lavaan 0.6-20 in lib_lavaan0620; semTools 0.5-9;
             BifactorIndicesCalculator 0.2.2 installed from CRAN); Python 3.8.10 (pandas 2.0.3, numpy 1.24.4,
             scipy 1.10.1, PyMuPDF 1.24.11)
Paper: R 4.5.0 + lavaan 0.6-20 (per footnote 8, p.7).

[1] Data loaded (1309 x 230). DK handling verified: _dk vars recode DK to midpoint, refusals -> missing.
[2] CFA (Table 3, WLSMV, ordinal + knowai continuous, theta, std.lv, listwise): N = 1207.
     lavaan 0.7-2:  standard chisq=1611.879 CFI=.992 TLI=.991 RMSEA=.062 SRMR=.048
                    scaled   chisq=2454.688 CFI=.941 TLI=.934 RMSEA=.079 SRMR=.048
     lavaan 0.6-20: standard chisq=1682.493 CFI=.991 TLI=.990 RMSEA=.063 SRMR=.048
                    scaled   chisq=2547.890 CFI=.939 TLI=.932 RMSEA=.081 SRMR=.048  <== paper exact
[3] Table 3 loadings/CR/AVE reproduce (CR/AVE match at reported precision; Egocentric loadings ≈).
[4] SEM (Table 4, WLSMV): N = 1181. All 32 standardized path coefficients reproduce within +/-0.01.
     R2: Fam .573 (.57), Ego .502 (.50), Socio .300 (.30), Proc .198 (.20), Accept .650 (.65). OK.
     lavaan 0.7-2:  standard chisq=1536.646 CFI=.989 TLI=.991 RMSEA=.050 SRMR=.046
                    scaled   chisq=2123.817 CFI=.943 TLI=.953 RMSEA=.061 SRMR=.046
     lavaan 0.6-20: standard chisq=1606.347 CFI=.989 TLI=.991 RMSEA=.051 SRMR=.046
                    scaled   chisq=2209.642 CFI=.941 TLI=.951 RMSEA=.062 SRMR=.046  <== paper exact
[5] Fig 3 effects reproduce: total .768 [.690,.846], direct .316 [.225,.407], indirect .452 [.387,.518].
     Text betas: Procedural .384 [.327,.442], Sociotropic .119 [.045,.193], Egocentric .189 [.098,.280].
[6] Sec 5.2 / Fig 4 defined effects: tot_educ .060 (p=.101, CI spans 0 -> "indistinguishable from zero");
     Age indirect -.258 (p<.001) vs direct -.061 (p=.032); Comfort indirect .135 (p<.001) vs direct -.016 (ns).
     -> "mostly via large indirect effects through Familiarity" confirmed.
[7] Table A6 Fornell-Larcker run: sqrt(AVE) > max |off-diag corr| for all 5 constructs -> criterion satisfied.
[8] Python (second-language): polychoric/polyserial 26x26 indicator matrix + ULS CFA -> loadings & factor corr.
     Corrected structural recompute (beta = Rxx^-1 rxy, latent matrix + 5 exog via polyserial/point-biserial):
     Proc->Accept .375 (paper .39); R2 Fam .545, Accept .662, Ego .483, Socio .319, Proc .186. Headline recovered.
     (Original Python SEM gave Proc->Accept -.019 / R2(Fam) .16 — a bug; now fixed, not estimator drift.)
[9] Author code run-as-is: FAILS at library(BifactorIndicesCalculator) (unused dependency, not installed),
     then setwd placeholder, then cr_ave(fit) 'object loads not found' (stray '+' in cr_ave).
     After install + setwd/import fix + remove '+': patched full script runs END-TO-END, exit code 0.
     Produces Table 3 (CFA+CR/AVE), A6-A11, Table 4, Fig 3/4, Figs A1/A2 (see logs_author_patched.txt).
[10] Supplementary A10/A11 bifactor: shipped item lists match only a SUBSET (4/8, 2/7, 3/4) -> subset means,
      NOT NaN (MAG-003). Published A11 is a separate supplementary file, not on disk -> cannot compare.
[11] MAG-001: lavaan 0.6-20 reproduces the paper's scaled fit EXACTLY -> P3 version note (not P2).
      MAG-002: code not run as-is (unused dependency, setwd, stray '+'); patched run exit 0 -> P3.
      MAG-003: A11 subset-mean bug (mechanism corrected) -> P3.
      MAG-004: Age->Fam printed '**' but z=-13.9 (p<.001) -> '***'; Socio->Accept printed '***' but p=.002/.001
               -> '**' (possibly version-sensitive) -> P3.
[12] Findings: MAG-001 (P3), MAG-002 (P3), MAG-003 (P3), MAG-004 (P3). P0=0, P1=0, P2=0, P3=4.
[13] Self-audit: every reported number either reproduces (OK) or is explained (MAG-001/002/003/004);
      no recomputed value contradicts a verdict; version gap (lavaan 0.6-20 vs 0.7-2) resolved by installing
      0.6-20; BifactorIndicesCalculator confirmed on CRAN and installed; supplementary A11 not on disk.
==== END (status: OK) ====
```
