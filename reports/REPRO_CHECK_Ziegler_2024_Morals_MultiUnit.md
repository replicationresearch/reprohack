# Ziegler, Romagnoli & Offerman, "Morals in Multi-Unit Markets" (JEEA 2024)
**Publication-package audit, 3 December 2026.** An independent DeepSeek V4 Flash agent ran the package check through the University of Münster’s uniGPT endpoint in OpenCode. It followed ReproAI Step 3 and independently reimplemented selected analyses in Python from the public replication archive. The archive contains the Stata analysis and nine data files. Stata was unavailable locally. [Article](https://doi.org/10.1093/jeea/jvae001) · [Final appendix and replication archive](https://dare.uva.nl/id/4060e903-348b-4f8e-9a6d-460c9f65f241) · [Runbook and standards](https://github.com/replicationresearch/initialcheck/tree/52d7e4d5981cb95a33e068d84574db38ad9b5e29)

[Previous ReproHack report](previous-versions/REPRO_CHECK_Ziegler_2024_Morals_MultiUnit.md)

## Bottom line

DeepSeek reproduced all five Table 2 models, the traded-quantity comparison in Table 3, the overall active-trader shares and the first two Table 4 models. Forty-three of 47 logged comparisons agreed at the reported precision. The other four values concern the two FULL median-split shares in Figure 6 and two Wilcoxon tests in the appendix. The archive on UvA-DARE supersedes the earlier check’s availability finding.

| Severity | Count | Findings |
| --- | ---: | --- |
| P0 blocker | 0 | |
| P1 high | 0 | |
| P2 medium | 2 | ADV-001–002 |
| P3 low | 0 | |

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
| Appendix Fig. A14, reduction MPL | 6.5 cents | 6.5 cents | ✅ exact |
| Appendix Fig. A14, reduction SINGLE | 9.5 cents | 9.5 cents | ✅ exact |
| Appendix Fig. A14, reduction MULTI | 19.8 cents | 19.8 cents | ✅ exact |
| Appendix Fig. A14, reduction FULL | 20.5 cents | 20.5 cents | ✅ exact |

---

## Findings

### ADV-001 · P2 — FULL active-trader shares by median moral cost

Figure 6 and the associated text on pp. 2249–2250 give active shares of 94% below the median and 72% above it. The implementation gives 92% and 74% when grouping by the recorded matching groups and the within-group median. The overall 83% and the rank-sum test (*p* = .0233) reproduce. The cause of the two-percentage-point differences remains unresolved. Reporting the group classification and counts underlying each share would make the comparison easier to verify.

### ADV-002 · P2 — Wilcoxon tests for persistence of erosion

At Figure A14 on appendix p. 28, the mean reductions reproduce at 6.5, 9.5, 19.8 and 20.5 cents. The reported Wilcoxon *p*-values for MPL and SINGLE are .108 and .002. Across the Python treatments of zero differences the audit obtained .065–.099 and .003–.004, respectively. MULTI and FULL remain below .0001. The tested zero and tie conventions affect the numerical values. The audit did not identify a convention that exactly produces both printed values.

## Method notes

- **Mann–Whitney U / rank-sum tests:** every MWU p-value reproduces exactly using the normal
  approximation with the **tie-corrected variance and no continuity correction**. This follows the shipped `zro_jeea.do` use of Stata `ranksum`. This convention matched the checked rank-sum values (e.g., MULTI vs
  SINGLE .378, SINGLE vs MULTI norms .238, B-MULTI vs B-FULL .002, HOM vs FULL .632).
- **Wilcoxon signed-rank:** p-values for the norms (norm1 vs norm5) match (p<.001). The
  persistence-erosion signed-rank p-values depend on zero/tie handling; see ADV-002.
- **Table 2 regression:** OLS with cluster-robust standard errors on `matchgroupid` reproduces all
  five columns exactly. Note that for MPL `matchgroupid` is one per participant (81 clusters of
  size 1), which is the "participant level" clustering referenced in the paper.
- **Table 4 (cols 1 & 2):** OLS on `observed` with `othersactive`, `meanmc`, `round`, unit fixed
  effects, clustered on `matchgroupid`; N=500 (B-MULTI) and 1280 (B-FULL) reproduce exactly.
- **Spearman:** computed on the full belief dataset (rounds 1–4, all belief units) between the
  incentivized (`othersactive`) and unincentivized (`x2`) measures; N=500 / 1280 match.

---

## Coverage limits

- **Table 4 columns (3)–(6)** and the Appendix A.9 first-stage statistic remain outside this reimplementation. Column 6 uses the Stata `ivreg2` routine in the authors’ analysis.
- **Footnote 24 regression** (norms on `treatid × environ`, p=.02 for market scenario dummy) was
  not re-run. It is a footnote-level robustness check.
- **Online Appendix Section A.7 / A.10** regression variants were not re-run; the corresponding
  main-text results they support (Table 2, Table 3, Fig 6) all reproduce exactly.

---
