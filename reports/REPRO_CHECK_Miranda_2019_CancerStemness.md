# ReproAI Reproducibility Check — Miranda et al. 2019 (PNAS 116:9020–9029)

**Publication-package audit, 3 December 2026.** An independent DeepSeek V4 Flash agent ran the package check through the University of Münster’s uniGPT endpoint in OpenCode. It followed ReproAI Step 3 and used Python 3.14.6, openpyxl 3.1.5 and pdftotext 26.07.0 on macOS. The scope was the PNAS article, final SI appendix and the two final workbooks. [Publication package](https://pmc.ncbi.nlm.nih.gov/articles/PMC6500180/) · [Runbook and standards](https://github.com/replicationresearch/initialcheck/tree/52d7e4d5981cb95a33e068d84574db38ad9b5e29)

[Previous ReproHack report](previous-versions/REPRO_CHECK_Miranda_2019_CancerStemness.md)

## Bottom line

| Severity | Count | IDs |
|----------|-------|-----|
| P0 blocker | 0 | — |
| P1 high | 0 | — |
| P2 medium | 1 | ADV-001 |
| P3 low | 1 | ADV-003 |

**Verdict:** The published supplementary workbooks are internally consistent and reproduce the shipped gene-set contents: the 109-gene curated stemness signature (Dataset S1A), the nine alternative stemness signatures (Dataset S1B), and the 201-gene cancer-testis antigen set (Dataset S2) all check out at the level of gene membership and count. The prior audit's P3 "SI figure version gap" is **resolved** by the presence of the final 16-page SI Appendix (Figs S1–S11); the Smith set appears in Fig. S2, and the dataset index is on SI p. 15. One **P2 label-vs-method mismatch** (ADV-001) survives cross-checking against the final article: the S1A column label is broader than (and, read literally, inconsistent with) the curation method actually described, and the curated set contains at least one immune-related gene (CCL26). **None of the headline statistical claims** (correlations, hazard ratios, ANOVA R², AUCs, p-values) can be independently recomputed from this package, because the source expression/mutation/score matrices are not shipped — these are recorded as not-independently-checkable with method notes, not as failures.

---

## 1. Scope and what the package contains

All four audited files match the archived SHA-256 manifest.

| Artifact | Contents |
|----------|----------|
| `miranda-published-article.pdf` | Main PNAS article, 10 pages, pp. 9020–9029 |
| `pnas.1818210116.sapp.pdf` | Final SI Appendix, 16 pages, Figs S1–S11, Key Resources Table, dataset index (p. 15) |
| `pnas.1818210116.sd01.xlsx` | Dataset S1: sheet `S1A Curated stemness signature` (Palmer / Ben-Porath proliferation / curated columns) and sheet `S1B Stemness gene signatures` (9 alternative sets) |
| `pnas.1818210116.sd02.xlsx` | Dataset S2: `S2 Cancer testis genes` (201 genes) |

**What is NOT in the package** (the reason most headline claims are not independently recomputable): no source expression matrices (TCGA, CCLE, GEO, scRNA-seq E-MTAB-6149), no mutation data, no supplemental score files (mRNAsi, ITH, CIBERSORT, neoantigen), and **no analysis code**. The SI Key Resources Table (pp. 1–2) lists the data/software as external (TCGABiolinks, CCLE, E-MTAB-6149, GSE30652, GSE39582, GSE81089, GSE15192, GSE31257, GSE76009; R 3.4.2, xCell, genefilter). The package supports computational checks of workbook contents.

---

## 2. Independent reimplementation table

| Script (mine) | Re-implements | Manuscript exhibit / claim | Status |
|---------------|---------------|----------------------------|--------|
| `verify_workbooks.py` | Workbook inspection: sheet names, row counts, per-column gene membership, duplicates, set relations | Dataset S1A (C4, C5), Dataset S1B, Dataset S2 (C14) | ✅ (with one P2 label finding) |

DeepSeek wrote and ran an independent Python workbook check against fresh copies.

---

## 3. Source-artifact checks — results

### 3.1 Dataset S1A — Curated stemness signature (C4, C5)

| Quantity | Manuscript | My recompute | Verdict |
|----------|-----------|--------------|---------|
| Gene count in curated signature | 109 (p. 9021) | 109 rows, 109 unique | ✅ |
| Curated ⊆ Palmer et al. set | — | True (109/109 curated genes present in Palmer column; `curated − palmer = 0`) | ✅ |
| Curated ∩ Ben-Porath proliferation | — | 0 literal-symbol matches. The alias check below identifies three former-symbol pairs. | ✅ |
| Duplicates in curated column | — | none | ✅ |
| Former-symbol pairs (ORC1L→ORC1, DLG7→DLGAP5, CCDC5→HAUS1) | — | All three former symbols in proliferation column; all three current symbols in curated column | ✅ (lower bound, 3 verified HGNC pairs — not a fresh alias sweep) |
| CCL26 membership | — | Palmer: True; proliferation: False; curated: True | ✅ for data; ⚠ for label (see ADV-001) |
| Palmer column duplicates | — | 1 duplicate (`NA`); 188 unique of 189 | ➖ (hygiene note, see ADV-003) |
| Proliferation column duplicates | — | many (926 unique of 1035) | ➖ (informational; no impact on curated set) |

**Header label (verbatim):** `Curated  (withouth immune and proliferative genes, annotated in TCGA)` — note the typo `withouth` (see ADV-003).

### 3.2 Dataset S1B — Alternative stemness signatures

| Set | Rows | Unique | Membership |
|-----|------|--------|------------|
| Benporath_ES1 | 379 | 361 | present |
| Benporath_ES2 | 40 | 40 | present |
| Bhattacharya_hESC | 88 | 88 | present |
| Shats_iPSC | 86 | 71 | present |
| Shats_Consensus | 80 | 80 | present |
| Benporath_Nanog | 360 | 360 | present |
| Benporath_Sox2 | 360 | 360 | present |
| Kim_Myc | 325 | 325 | present |
| Smith_Human Epithelial ASC | 49 | 49 | present (published version only) |

All nine sets present; the Smith_Human Epithelial ASC set is correctly included in the published version. The **Smith set** is the one referenced in SI Fig. S2 (see §5).

### 3.3 Dataset S2 — Cancer-testis antigen genes (C14)

| Quantity | Manuscript | My recompute | Verdict |
|----------|-----------|--------------|---------|
| Gene count | 201 (p. 9023) | 201 rows, 201 unique | ✅ |
| Duplicates | — | none | ✅ |
| Header | "Cancer Testis Antigens" | Matches the article’s description | ✅ |

---

## 4. Which source-data estimates CANNOT be independently recomputed from this package

Every headline estimate requires external source data / score matrices that are **not shipped**. These are marked ➖ (not independently checkable) with method notes — none are treated as failures. Grouped by required source:

| Claim IDs (from the claim inventory) | Required source | Reason not recomputable |
|--------------------------------------|-----------------|-------------------------|
| C1, C2 (21 cancers; 8,290 primary TCGA) | TCGA RNA-seq | Sample counts and per-sample expression not in package |
| C7 (GSE30652 multiclass AUC 0.92 vs 0.91) | GEO GSE30652 + OCLR/ssGSEA code | Validation cohort and scoring code not shipped |
| C8 (Spearman ρ = 0.43 / 0.74 / 0.66) | Malta et al. + 2 signatures' scores | Cross-signature score matrices not shipped |
| C9 (scRNA-seq >52,000 cells, 5 patients) | E-MTAB-6149 | Single-cell expression not shipped |
| C10 (CCLE 1,048 cell lines) | CCLE | Cell-line expression not shipped |
| C11 (6,682 TCGA samples with mutation calls) | Firebrowse | Mutation data not shipped |
| C12 (ERV in 4,252 samples; 33 ERVs) | ERV-specific read-mappings | ERV expression not shipped |
| C13 (CCLE 11 ERVs; "three of three") | CCLE + ERV mapping | ERV expression not shipped |
| C16 (61 of 109 genes retained in scRNA-seq ssGSEA) | scRNA-seq expression | Per-cell expression not shipped |
| C17 (ERV permutation, n = 1,000) | vegan + ERV expression | Input not shipped; permutation unseeded/not reproducible from package |
| C18–C56 (Figs 1–6 statistical results) | all of the above | Fig 1–6 estimates require the source cohorts |
| C3, C6 (ssGSEA with modified Palmer set; Palmer derived from >3,200 samples) | Palmer set source + expression | Set derivation not verifiable from shipped data alone |
| C57–C60 (directional/interpretive) | derived from the above | not independently computable from package |
| C15 (R > 3.4.2) | — | Environment note; see ADV-003 (minor internal inconsistency with Key Resources "R 3.4.2") |

The workbooks supply curated gene lists. Re-estimation of the headline statistics requires expression, mutation or score data from external sources and implementation of the scoring and models.

---

## 5. Prior concerns checked against final locators

### Prior ADV-001 (P2) — Curated S1A column label broader than described method
- **Final locator:** article p. 9021, Results "Derivation and Comparison of Stemness Signatures": The authors describe omitting Palmer’s immune cluster and Ben-Porath proliferation markers.
- **My independent check:** Confirmed and refined. The S1A label is `Curated (withouth immune and proliferative genes, annotated in TCGA)`. The method removes only **Palmer's specific immune cluster** + **Ben-Porath proliferation markers**, not all immune genes. The curated set (109 genes, all present in the Palmer column) retains **CCL26** (eotaxin-3, an immune-related chemokine), so under a literal reading of "without immune genes" the label is **inconsistent with its own contents**. The label also adds "annotated in TCGA," which the described method does not mention. **Severity P2.** The header misdescribes the workbook contents. Effects on the reported estimates were outside the check. A more specific label would name Palmer’s immune cluster and explain the TCGA annotation.

### Prior ADV-002 (P3) — SI figure version gap
- **Final locator:** the final SI Appendix is now available (16 pages, Figs S1–S11, dataset index on p. 15). The version gap is **resolved** — the published SI was retrieved and checked.
- **Final exhibit details.** Figure S2D compares the Palmer-derived curated, Shats and Smith sets. Figures S2E and S2F describe correlations with the Shats and Smith scores. The workbook index appears on SI p. 15.

---

## 6. Findings

### P2 — ADV-001: Curated S1A label is broader than (and literally inconsistent with) the method
- **What:** The S1A curated column label says "without immune and proliferative genes," but the described method (p. 9021) only removes Palmer's **specific immune cluster** plus Ben-Porath proliferation markers; the retained curated set contains CCL26, an immune-related gene.
- **Evidence:** Label (verbatim, incl. typo): `Curated  (withouth immune and proliferative genes, annotated in TCGA)`. CCL26 ∈ curated set (verified); CCL26 is eotaxin-3/chemokine. Article p. 9021 method text (locator above).
- **Why it matters:** A reader relying on the literal label may infer a stricter curation (no immune genes at all) than was actually applied.
- **Suggested fix:** Reword the label to match the method; remove/drop "annotated in TCGA"; fix the `withouth` typo.

### Resolved — ADV-002: SI version gap
- **What:** Prior audit flagged a gap because only the bioRxiv preprint SI (S1–S6) was available. The final PNAS SI Appendix (S1–S11) is now in the package and verified.
- **Evidence:** 16-page `pnas.1818210116.sapp.pdf`; Figs S1–S11 located on SI pp. 4–14; Smith set referenced in Fig. S2 (p. 5); datasets indexed on p. 15.
- **Status:** Closed (resolved) — no outstanding gap. The Smith set appears in Fig. S2 and the index on SI p. 15.

### P3 — ADV-003: Minor hygiene (typo + version-statement inconsistency)
- **What:** (a) S1A header typo `withouth`; (b) article Methods specify R newer than 3.4.2, while the SI Key Resources Table lists R 3.4.2; (c) Palmer column contains one `NA` placeholder value (188 unique of 189).
- **Evidence:** S1A cell C1 value, article p. 9028 text; SI Key Resources Table (p. 2, "R 3.4.2"); Palmer column duplicate `NA`.
- **Why it matters:** Cosmetic / documentation only; none affect the gene sets or any inference.
- **Suggested fix:** Correct the typo; reconcile the R-version phrasing between Methods and Key Resources; clarify the `NA` placeholder.

---

## 7. What this package already does right

1. **Dataset S1A (109-gene curated signature):** The 109 entries are unique and present in the Palmer column. The workbook has zero literal-symbol matches with the proliferation column.
2. **Dataset S1B:** all nine alternative signatures present; the published-version Smith_Human Epithelial ASC set (49 genes) is correctly included.
3. **Dataset S2 (201 CT genes):** count (201) and uniqueness verified; header matches the article's "CT genes … curated by the CTdatabase."
4. **Workbook integrity:** sheet names and cell values consistent; no corruption; gene counts match the article text (109, 201).
5. **Former-symbol handling:** Three entries in the curated column match previous HGNC symbols in the proliferation column. Their effect on the reported scores was unmeasured.

---

## 8. What this audit does not guarantee

1. **Headline statistical claims remain unverified.** all C1–C3, C7–C13, C16–C60 require external source data that is not shipped. These are not failures; they are out of scope for a package-only recompute.
2. **No source expression / mutation / score matrices and no analysis code** are in the package, so the source-cohort statistical models remain unverified.
3. **No whole-genome alias sweep:** the former-symbol check is a lower bound from three verified HGNC pairs.
4. **Venn-diagram numbers in SI Fig. S2D** (curated vs Shats vs Smith) were not read from the figure image; I verified only the underlying set relations (curated∩Shats_Consensus = 2 genes [KIF20A, PAICS]; curated∩Smith = 0; Shats∩Smith = 1).
5. **No treatment-efficacy / clinical-outcome claim** was assessed (none stated).
6. **Byte-level output comparison** is not applicable — there are no regenerated outputs to diff.

---
