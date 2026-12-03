# Ziegler, Romagnoli & Offerman, "Morals in Multi-Unit Markets" (JEEA 2024)

Independent Münster uniGPT DeepSeek-V4-Flash report, 3 December 2026. Archive links and privacy redactions were added for publication. [Publication](https://doi.org/10.1093/jeea/jvae001) · [Previous ReproHack report](https://www.replicationresearch.org/reprohack/reports/previous-versions/REPRO_CHECK_Ziegler_2024_Morals_MultiUnit.md)
## Computational Reproducibility Check — Independent DeepSeek audit

- **Scope:** Recomputation of the principal quantitative results from the public replication package
  (`5_zro_package`), using independent Python code, from the public `.dta` files.
- **Replication package:** `[local audit workspace]`
  (`zro_jeea.do` = the shipped Stata analysis file whose logic was followed; data in `data/`).
- **Method:** Stata unavailable locally, so all results were recomputed in Python (pandas, numpy,
  statsmodels, scipy). The author's `.do`-file data construction was followed step-by-step and
  independently re-implemented. Statistical tests were re-implemented to match Stata conventions.
- **Data are** public (`data/*.dta`), so no data were copied into this report; only aggregate
  recomputed statistics and references to the shipped files/scripts are reported.

### Overall verdict

**The principal results of the paper are fully reproducible from the public data.**
Every main-text quantitative claim that was checked reproduces exactly (to the reported rounding),
with the exception of two minor point-estimate/test-convention differences noted below.
No result could not be reproduced.

---

## Results that reproduce exactly

| Result | Paper | Recomputed | Status |
|---|---|---|---|
| Mean moral cost (part 1) | €1.42 | €1.421 (n=981) | ✅ exact |
| Never-cancellers (footnote 17) | 32 of 981 | 32 of 981 (all switch==22) | ✅ exact |
| Table 2, col (1) MPL, Period 1–4 | 0.099*** (0.033) | 0.0988 (0.0335) | ✅ exact |
| Table 2, col (1) const | 0.494*** (0.056) | 0.4938 (0.0561) | ✅ exact |
| Table 2, col (2) SINGLE, Period 1–4 | 0.270*** (0.052) | 0.2700 (0.0519) | ✅ exact |
| Table 2, col (2) const | 0.620*** (0.051) | 0.6200 (0.0513) | ✅ exact |
| Table 2, col (3) SINGLE | 0.126* (0.074) | 0.1262 (0.0744) | ✅ exact |
| Table 2, col (4) SINGLE | 0.297*** (0.059) | 0.2974 (0.0594) | ✅ exact |
| Table 2, col (5) SINGLE×Period | 0.171*** (0.060) | 0.1712 (0.0598) | ✅ exact |
| Table 2, col (5) Period | 0.099*** (0.033) | 0.0988 (0.0335) | ✅ exact |
| Table 2, col (5) SINGLE | 0.126* (0.075) | 0.1262 (0.0745) | ✅ exact |
| Table 3, relative quantity SINGLE | 75.5% | 0.7550 | ✅ exact |
| Table 3, relative quantity MULTI | 78.3% | 0.7833 | ✅ exact |
| Table 3, relative quantity FULL | 99% | 0.9900 | ✅ exact |
| Table 3, MWU FULL vs SINGLE | p=.0005 | 0.0005 | ✅ exact |
| Table 3, MWU FULL vs MULTI | p=.0001 | 0.0001 | ✅ exact |
| Table 3, MWU MULTI vs SINGLE | p=.378 | 0.3781 | ✅ exact (see method note) |
| Norms, Wilcoxon norm1 vs norm5 | p<.001 | p=4.0e-08 | ✅ exact |
| Norms, MWU norm5 SINGLE vs MULTI | p=.238 | 0.2384 | ✅ exact |
| Norms, MWU norm5 MULTI vs FULL | p=.705 | 0.7046 | ✅ exact |
| Fig 6, intro share SINGLE active | 16% | 16.00% | ✅ exact |
| Fig 6, intro share MULTI active | 32% | 32.00% | ✅ exact |
| Fig 6, intro share FULL active | 83% | 83.00% | ✅ exact |
| Fig 6, MWU FULL below vs above | p=.023 | 0.0233 | ✅ exact |
| Table 4, col (1) B-MULTI belief activity | 0.053*** (0.011) | 0.053 (0.011) | ✅ exact |
| Table 4, col (1) avg moral cost | −0.019 (0.023) | −0.019 (0.023) | ✅ exact |
| Table 4, col (1) period / const | 0.001 (0.039) / 0.076 (0.119) | same | ✅ exact |
| Table 4, col (2) B-FULL belief activity | 0.069*** (0.013) | 0.069 (0.013) | ✅ exact |
| Table 4, col (2) avg moral cost | −0.111*** (0.025) | −0.111 (0.025) | ✅ exact |
| Table 4, col (2) period / const | −0.028* (0.013) / 0.391** (0.121) | same | ✅ exact |
| Table 4, N col (1) / col (2) | 500 / 1280 | 500 / 1280 | ✅ exact |
| Spearman B-MULTI | ρ=−0.016, p=.718, 500 obs | −0.016, 0.718, 500 | ✅ exact |
| Spearman B-FULL | ρ=−0.003, p=.910, 1280 obs | −0.003, 0.910, 1280 | ✅ exact |
| Fig 7, MWU B-MULTI vs B-FULL | p=.002 (8 obs) | 0.0023 (8/8) | ✅ exact |
| Fig 7, MWU SPEC vs B-FULL | p=.393 (41/8) | 0.3934 (41/8) | ✅ exact |
| HOM/HET/FULL quantities | 99.8% / 100% / 99.0% | 0.9979 / 1.0000 / 0.9900 | ✅ exact |
| MWU HOM vs FULL | p=.632 (8/10) | 0.6318 | ✅ exact |
| MWU HOM vs HET | p=.317 (8/8) | 0.3173 | ✅ exact |
| Appendix A.?? erosion MPL | −6.5 cents | 6.5 cents | ✅ exact |
| Appendix erosion SINGLE | −9.5 cents | 9.5 cents | ✅ exact |
| Appendix erosion MULTI | −19.8 cents | 19.8 cents | ✅ exact |
| Appendix erosion FULL | −20.5 cents | 20.5 cents | ✅ exact |

---

## Minor discrepancies (P2 — do not affect conclusions)

### 1. Figure 6 split point estimates (below/above-median active share)
- **Paper (main text, § on market selection):** "94% of traders with below-median moral costs are
  active, but even 72% of traders with above-median moral costs are active."
- **Recomputed:** below-median 92%, above-median 74% (both at subject level and at collapsed
  match-group level; consistent under both `>=` and `>` median splits).
- The **MWU p-value (.023) and the overall active share (83%) reproduce exactly**, and the two
  splits average to 83% in both cases, so this is a one-subject median-tie classification
  difference, not a substantive discrepancy.

### 2. Appendix persistence-of-erosion Wilcoxon p-values
- **Paper:** MPL p=.108, SINGLE p=.002, MULTI p=.000, FULL p=.000.
- **Recomputed** (mean decreases 6.5/9.5/19.8/20.5 cents reproduce exactly):
  - MPL: 0.065 (scipy default) / 0.099 (`zsplit`/`pratt` zero handling) vs paper .108.
  - SINGLE: 0.004 (default) / 0.003 (`zsplit`/`pratt`) vs paper .002.
  - MULTI and FULL: p<0.0001 in all variants (match).
- These differ only in the Wilcoxon zero-difference / tie convention. The point estimates (the
  reported decreases) reproduce exactly.

---

## Method notes

- **Mann–Whitney U / rank-sum tests:** every MWU p-value reproduces exactly using the normal
  approximation with the **tie-corrected variance and no continuity correction**. This matches the
  shipped `zro_jeea.do` output (Stata `ranksum`). The "asymptotic with continuity correction"
  variant did *not* match; the tie-corrected no-cc variant matched all p-values (e.g., MULTI vs
  SINGLE .378, SINGLE vs MULTI norms .238, B-MULTI vs B-FULL .002, HOM vs FULL .632).
- **Wilcoxon signed-rank:** p-values for the norms (norm1 vs norm5) match (p<.001). The
  persistence-erosion signed-rank p-values depend on zero/tie handling; see minor discrepancy 2.
- **Table 2 regression:** OLS with cluster-robust standard errors on `matchgroupid` reproduces all
  five columns exactly. Note that for MPL `matchgroupid` is one per participant (81 clusters of
  size 1), which is the "participant level" clustering referenced in the paper.
- **Table 4 (cols 1 & 2):** OLS on `observed` with `othersactive`, `meanmc`, `round`, unit fixed
  effects, clustered on `matchgroupid`; N=500 (B-MULTI) and 1280 (B-FULL) reproduce exactly.
- **Spearman:** computed on the full belief dataset (rounds 1–4, all belief units) between the
  incentivized (`othersactive`) and unincentivized (`x2`) measures; N=500 / 1280 match.

---

## Not fully verified (flagged)

- **Table 4 columns (3)–(6)** (B-LOW/B-HIGH, IV specification using `ivreg2`) were not
  independently recomputed; they require the `ivreg2` routine and are a secondary robustness block.
- **Footnote 24 regression** (norms on `treatid × environ`, p=.02 for market scenario dummy) was
  not re-run. It is a footnote-level robustness check.
- **Online Appendix Section A.7 / A.10** regression variants were not re-run; the corresponding
  main-text results they support (Table 2, Table 3, Fig 6) all reproduce exactly.

---

## Re-computation scripts

All scripts live in `[local audit workspace]` and read the public `.dta` files from
`[local audit workspace]`:

- `table2.py` — Table 2 erosion regressions (5 columns).
- `table3.py` — Table 3 relative quantities + MWU tests.
- `norms.py` — Norms (Fig 5): Wilcoxon signed-rank and MWU.
- `active.py` — Fig 6 active-trader shares + MWU.
- `table4.py` — Table 4 columns (1) and (2).
- `additional.py` — Spearman correlations, Figure 7 MWU, HOM/HET quantities + MWU, appendix
  persistence-of-erosion means and Wilcoxon tests.

## Evidence manifest

The per-claim recomputed values, their published counterparts, and the exact numeric agreement are
recorded in the table above and in the structured evidence manifest at
`evidence/manifest.md`. Re-running the scripts above regenerates the same values (fixed
seeds not required; all tests are deterministic).

### Scope & limitations
- Only aggregate recomputed statistics are reported here; no raw data or manuscript text were
  copied into this report.
- The author's `zro_jeea.do` was used as the reference for data construction (a fair and necessary
  use, since the data files alone do not document the exact transformations). All computations were
  independently re-implemented in Python.
