# ReproAI Reproducibility Check — Miranda et al. 2019

## Header
- **Engine:** DeepSeek V4 Flash (provider `unigpt`, model `DeepSeek-V4-Flash`)
- **Rules:** ReproAI/REPRO_STANDARDS.md (v1)
- **Audit date:** 2026-11-23
- **Package audited:** Miranda A, Hamilton PT, Zhang AW, et al. *Cancer stemness, intratumoral heterogeneity, and immune response across cancers.* PNAS 2019;116(18):9020–9029. doi:10.1073/pnas.1818210116
- **Mode:** static (published PDF + shipped supplementary data). No source-data recomputation (see scope).
- **Host environment:** Windows; Python 3.8.10; PyMuPDF 1.24.11; openpyxl. (Paper analyses were in R > 3.4.2; R was **not** run here.)

## Scope (as approved by user)
Only the paper's **own supplementary data** was retrieved. The paper's headline statistics are
computed from large external sources (TCGA RNA-seq 8,290 primary samples / 21 types, CCLE,
multiple GEO cohorts, scRNA-seq E-MTAB-6149, Firebrowse mutations, and Thorsson/Andor/Malta
supplemental scores). Those were **not** downloaded; every claim depending on them is marked
➖ (not independently checkable) with a method note (§4), **not** a bare "cannot verify."

### Data files retrieved
| File | Source | Size | Note |
|------|--------|------|------|
| `extracted/paper.pdf` | ReproHack folder (published PNAS) | 1.97 MB | reference copy |
| `extracted/SI_figures.pdf` | bioRxiv 352559 (preprint SI) | 1.60 MB | **Figs S1–S6 only** (see gap below) |
| `extracted/Dataset_S1_stemness_signatures.xlsx` | bioRxiv 352559-2 | 44 KB | S1A + S1B |
| `extracted/Dataset_S2_CT_antigens.xlsx` | bioRxiv 352559-3 | 12 KB | S2 |

## Bottom line
| Severity | Count |
|----------|-------|
| P0 (blocker) | 0 |
| P1 (high) | 0 |
| P2 (medium) | 1 |
| P3 (low) | 4 |

**Verdict:** The shipped data artifacts are internally consistent and their headline counts
match the manuscript (a 109-gene curated stemness signature; 201 cancer-testis antigen genes;
8 alternative stemness gene sets). The curation derivation chain is verifiable and correct in
its implemented mechanism (Palmer immune cluster removed; Ben-Porath proliferative signature
removed). However, **none of the paper's headline statistical claims could be independently
recomputed** in this scope, because every one of them requires the TCGA/CCLE/GEO source data.
The check therefore cannot attest to the paper's results; it attests to the integrity and
internal consistency of the shipped data files. Findings (after independent re-verification, 2026-12-01) are one method-implementation gap (three
Ben-Porath proliferation genes survive because of outdated gene symbols) and four
hygiene/provenance/documentation issues. No defect that changes the paper's conclusions was found.

---

## Independent verification table (data-artifact level)
| Artifact | Re-implements / verifies | Manuscript claim | Status |
|----------|--------------------------|------------------|--------|
| Dataset S1A curated column | Gene count | "109 gene signatures (Dataset S1A)" | ✅ 109 unique |
| Dataset S1A derivation | 188 Palmer − 26 proliferative − 53 immune cluster = 109 | "omitted immune cluster … omitted cell proliferation markers" | ✅ mechanism verified |
| Dataset S1A | immune-gene screen | "without immune … genes" | ⚠ CCL26 retained (header wording only, ADV-001) |
| Dataset S2 | Gene count | "a set of 201 CT genes (Dataset S2)" | ✅ 201 unique, no dups |
| Dataset S1B | Signature inventory | "other published stemness gene sets (18,19,25)" | ⚠ 8 sets (paper gives no count); `Kim_Myc` has no explicit reference; dups present |

## Numerical reproducibility (per exhibit)
Legend: ✅ identical · ≈ close · ⚠ discrepant · ➖ not independently checkable

### Dataset S1A — curated 109-gene stemness signature
| Quantity | Manuscript | Reimplementation | Verdict |
|----------|-----------|------------------|---------|
| Signature size | 109 genes (p9021) | 109 unique genes (S1A curated col) | ✅ |
| Curated ⊆ Palmer set | derived from Palmer | 109/109 ⊂ Palmer | ✅ |
| Curated ∩ Ben-Porath proliferative | should be 0 | 0 | ✅ |
| Derivation arithmetic | 189→109 | 189 Palmer cells = 187 gene symbols + 2 literal `NA`; 187 − 26 (exact overlap with Ben-Porath column) − 52 (other removed) = 109 | ✅ |
| Immune-cluster removal | should remove immune genes | HLA-DMB/DPA1/DQA1/DRB5, CCR1, CD53, PTPRC, GIMAP1/5/6/7/8, IL10RA, MS4A7, PECAM1, PILRB, RSAD2, TNFSF10 … all absent from curated | ✅ |
| Immune genes remaining in curated | none expected | **CCL26 (eotaxin-3, CC chemokine)** present | ⚠ ADV-001 |
| Ben-Porath proliferation genes remaining (alias-aware match) | none expected | ORC1 (=ORC1L), DLGAP5 (=DLG7), HAUS1 (=CCDC5) | ⚠ ADV-002 |
| Other mitosis/cell-cycle genes remaining (not in the Ben-Porath list) | not covered by the stated method | CENPH, CENPI, KIF20A, KIF7, MIS18A, RAD1 ... | ➖ note only (ADV-002) |

### Dataset S2 — 201 cancer-testis antigen genes
| Quantity | Manuscript | Reimplementation | Verdict |
|----------|-----------|------------------|---------|
| Gene count | 201 CT genes (p9023) | 201 unique, 0 duplicates | ✅ |
| Membership | CTdatabase-curated | ACRBP, CTCFL, MAGEA6/8/9B, TPTE, ROPN1, TSGA10, RGS22 … consistent with known CT antigens | ✅ (spot check) |

### Dataset S1B — 8 alternative stemness signatures
| Signature | n | unique | duplicates |
|-----------|---|--------|-----------|
| Benporath_ES1 | 379 | 361 | 18 |
| Benporath_ES2 | 40 | 40 | 0 |
| Bhattacharya_hESC | 88 | 88 | 0 |
| Shats_iPSC | 86 | 71 | 15 |
| Shats_Consensus | 87 | 80 | 7 |
| Benporath_Nanog | 360 | 360 | 0 |
| Benporath_Sox2 | 360 | 360 | 0 |
| Kim_Myc | 325 | 325 | 0 |
Names correspond to Ben-Porath (ES1/ES2/Nanog/Sox2), Bhattacharya (hESC), Shats (iPSC/Consensus) — consistent with refs 18/19/25. **`Kim_Myc` has no explicit reference in the paper** (the text only names NANOG, SOX2 and MYC signalling, p9022).

### Claims requiring external source data (all ➖)
Every headline statistic — C18–C22 (Fig 1 survival), C24–C31 (Fig 2 immunity), C33–C34
(purity/scRNA-seq), C35–C41 (IHC cohorts), C42–C45 (ITH), C46–C51 (mutation/CT/ERV),
C52–C56 (cell-intrinsic) — was **not** recomputed because it requires the TCGA/CCLE/GEO
source data. Each is recorded in `claims_inventory.md` as [EXT]. Representative examples:
- ρ = −0.60, P = 0.004 (median stemness vs median OS, n=21) → requires TCGA clinical + stemness scores
- 54% adjusted R² (ANOVA, Fig 1A) → requires TCGA expression + ssGSEA
- ρ = 0.75, P = 0.008 (clonality, Andor) → requires Andor et al. supplemental
- ρ = −0.22, P < 10⁻¹⁰ (CCLE IFN) → requires CCLE expression
- 0.92 vs 0.91 multiclass AUC (GSE30652) → requires the validation expression matrix

---

## Findings

### ADV-002 — P2 (proliferation-gene removal incompletely implemented; upgraded from P3)
**What:** The paper (p9021) says Ben-Porath proliferation markers were omitted. The set
difference used to build S1A was evidently done on gene symbols, and the Ben-Porath column uses
pre-2012 symbols. Three genes that are in that column under an old symbol remain in the
curated signature under the current symbol: **ORC1** (Ben-Porath: ORC1L), **DLGAP5** (DLG7) and
**HAUS1** (CCDC5).
**Evidence:** Alias-aware match against the HGNC complete set (downloaded 2026-12-01): exact
symbol overlap Palmer and Ben-Porath = 26; alias-aware overlap = 29; the extra 3 are exactly these
genes, all present in the curated column. Other Ben-Porath column entries also carry old symbols
(DNA2L, CDC45L, ORC3L, DLG7 ...). Separately, KIF20A, CENPH, CENPI, KIF7, MIS18A, BOD1, CDC123, RAD1 are
cell-cycle associated but are not in the Ben-Porath column at all, so their retention is not a
violation of the stated method (the original ADV-002 conflated the two groups).
**Why it matters:** 3/109 genes (2.8%) that the stated rule should have removed remain; the effect
on ssGSEA scores is expected to be small, but it is a verifiable departure from the described
method. HGNC previous-symbol matching was used; HAUS1/CCDC5 is the least certain of the three.
**Suggested fix:** Harmonise symbols (HGNC) before the set difference and re-run the signature;
report the effect on the stemness scores.

### ADV-001 — P3 (header wording, low impact; downgraded from P2)
**What:** The curated 109-gene signature (Dataset S1A) retains **CCL26** (eotaxin-3, a CC
chemokine), although the column header says "withouth immune and proliferative genes".
**Evidence:** `Dataset_S1_stemness_signatures.xlsx`, S1A sheet, curated column row 69; CCL26 is
also in the Palmer column (row 97) and absent from the Ben-Porath proliferative column. A
name-pattern screen of the curated set (CCL*, CXCL*, CCR*, CXCR*, IL*, HLA*, CD*, TNF*, IFN*,
TLR*, KIR*, LILR*) returns only CCL26 as a true immune gene (CDC123, CDH6 are false hits).
**Why it matters / severity:** The paper (p9021) states only that the *immune gene cluster that
Palmer et al. identified* was omitted, not every immune-related gene. Whether CCL26 belonged to
that cluster cannot be checked without the Palmer 2012 supplement, so the manuscript claim is
not shown to be violated; only the spreadsheet header is broader than the method. 1/109 genes.
**Suggested fix:** Reword the header to "without the PCA-identified immune gene cluster", or
confirm that CCL26 was not part of that cluster.

### ADV-003 — P3 (data hygiene)
**What:** (a) Leading whitespace in a Palmer gene symbol `' FBXO22'` (S1A row 80); (b) two literal
`"NA"` strings in the Palmer column (S1A rows 143, 179); (c) header typo `"withouth"`; (d) the
Ben-Porath column of S1A has 1,035 entries but only 926 unique symbols (109 symbols listed twice).
**Evidence:** `Dataset_S1_stemness_signatures.xlsx`, S1A sheet raw cells.
**Why it matters:** Cosmetic, but `NA` as a non-gene value and a whitespace-prefixed symbol can
break naive parsing and are provenance noise.
**Suggested fix:** Trim symbols, replace `NA` placeholders, fix the typo.

### ADV-004 — P3 (duplicates + provenance gap)
**What:** Three S1B signatures contain within-signature duplicate gene symbols
(Benporath_ES1: 18, Shats_iPSC: 15 (86 entries, 71 unique; originally mis-stated as 11), Shats_Consensus: 7).
Also, the `Kim_Myc` signature has no explicit reference in the manuscript's reference list (refs
18, 19, 25 are Shats, Ben-Porath, Bhattacharya; the name suggests a Kim et al. MYC network
signature, source unverified).
**Evidence:** `Dataset_S1_stemness_signatures.xlsx`, S1B sheet; grep of the paper confirms no
"Kim" entry in the references.
**Why it matters:** Duplicates are deduplicated by GSVA/ssGSEA so do not change results; the
uncited `Kim_Myc` set is a provenance gap for a dataset the paper claims reproduces the finding.
**Suggested fix:** Deduplicate; cite the source of the MYC signature.

### ADV-005 — P3 (undocumented filtering step; new)
**What:** The S1A curated column header reads "annotated in TCGA", and 52 non-proliferation Palmer
genes were removed, but the paper describes only two removals (immune cluster, proliferation).
The removed set includes immune-lineage genes (HLA-D*, PTPRC, CD53, GIMAP*, CCR1, ...) but also
genes that are neither immune nor Ben-Porath proliferative: e.g. MALAT1, SAT1, JUNB, MXI1,
SMARCC2 and unmapped identifiers (C10orf128, C1orf135, C4orf52, C5orf56, FKSG49, LOC285431,
LOC400931, FAM185BP, WASH3P).
**Why it matters:** The removal criteria beyond the two stated are only hinted at in a header.
The "53 immune" figure in the first version of this report was not supported (it counted the
`NA` placeholder and all other removals). Which of the 52 were removed as immune cluster versus as
not annotated in TCGA cannot be separated from the shipped file.
**Suggested fix:** State the TCGA-annotation filter in Methods and flag per gene the reason for removal.

---

## What this package already does right
- **Correct headline counts.** 109-gene signature and 201 CT genes match the manuscript exactly.
- **Verifiable, clean derivation.** Curated set is a strict subset of the Palmer set, has no
  duplicate genes, and exactly realizes "Palmer − immune cluster − Ben-Porath proliferative."
- **Immune-cluster removal is real.** The expected immune genes (HLA-D*, CCR1, PTPRC, GIMAP*,
  CD53, MS4A7, PECAM1, RSAD2, TNFSF10, IL10RA) are all absent from the curated set.
- **CT list is clean.** 201 unique entries, no duplicates, plausible CT antigens. It shares 0 genes with the curated stemness signature or with the Palmer set, so the CT-stemness association (Fig 5C) is not inflated by gene overlap (11 CT genes lie in the Ben-Porath column).
- **Alternative signatures are largely independent of the curated one.** Overlap with the 109 genes is small (ES1 16, Nanog 9, Kim_Myc 9, Sox2 8, others 5 or fewer), supporting the robustness analysis; note, however, that several alternative sets contain many Ben-Porath proliferation genes (Shats_Consensus 60/80, ES1 71/361, Kim_Myc 52/325), so they do not control for proliferation the way the curated set does.

## What this audit does not guarantee
- **No headline statistic was recomputed.** All of the paper's ρ/P/effect sizes depend on the
  TCGA/CCLE/GEO/scRNA-seq source data, which were out of scope. This audit cannot attest to the
  paper's results, only to the shipped data artifacts.
- **SI version gap.** The SI figures retrieved are the **bioRxiv preprint** set (Figs S1–S6). The
  published PNAS SI Appendix (Figs S1–S11) could not be retrieved (PNAS returns HTTP 403 from
  this environment). The preprint SI legends also differ from the published figure numbering.
- **Figures are rasterized**; embedded numeric values in the SI figures were not extracted.
- **Palmer gene-set annotation** (which genes formed the PCA "immune cluster") was not available
  independently, so the immune-cluster membership was inferred from the dataset, not the source.

## Artifacts on disk
- `ReproHack/extracted/` — untouched reference copies (paper.pdf, SI_figures.pdf, Dataset_S1, Dataset_S2)
- `ReproHack/exec_check/claims_inventory.md` — full 60-claim inventory with page refs + [SHIP]/[EXT] tags
- `ReproHack/exec_check/architecture_report.json`
- `ReproHack/exec_check/risk_register.json`
- `ReproHack/exec_check/advisory_plan.json`
  (the three JSON files and `claims_inventory.md` were NOT updated in the 2026-12-01 re-verification; where they disagree with this report, this report prevails)

---

## Independent re-verification (Claude, 2026-12-01)
Method: reopened Dataset S1/S2 with openpyxl, recomputed all counts and set operations, added an
alias-aware gene-symbol match using the HGNC complete set, and re-read the paper text (p9021-9023,
Methods). Source-data claims (TCGA, CCLE, GEO) remain not checkable here and were not touched.

| Original finding | Verdict | Evidence |
|---|---|---|
| 109 curated genes; 201 CT genes; curated is a subset of Palmer; zero overlap with Ben-Porath column | Confirmed | 109/109 unique; 201 unique; curated minus Palmer = 0; exact overlap with Ben-Porath column = 0 |
| Derivation "188 Palmer − 26 − 53 = 109" | Corrected | Palmer column = 189 cells = 187 genes + 2 literal `NA`. Correct arithmetic: 187 − 26 − 52 = 109. The "53" included an `NA`. |
| ADV-001 CCL26 retained (P2) | Corrected, downgraded to P3 | Fact confirmed (the only immune gene in the set). The paper only claims omission of Palmer's immune gene cluster; membership of CCL26 in that cluster is unknown. The inconsistency is in the sheet header wording. |
| ADV-002 ~10 proliferation genes retained (P3) | Corrected, upgraded to P2 | Only 3 of the 10 (ORC1, DLGAP5, HAUS1) are Ben-Porath genes under old symbols (ORC1L, DLG7, CCDC5), i.e. a real miss of the stated rule. The other 7 are not in the Ben-Porath list, so were not violations. |
| ADV-003 whitespace, `NA`, typo | Confirmed (plus: Ben-Porath column has 109 repeated symbols) | rows 80, 143, 179 verified |
| ADV-004 S1B duplicates; Kim_Myc uncited | Corrected | ES1 18, Consensus 7 confirmed; Shats_iPSC is 15 (86 − 71), not 11. Kim_Myc: no reference entry confirmed, but the paper text does mention MYC signalling signatures. |
| New: ADV-005 undocumented TCGA-annotation filtering | New (P3) | header text; 52 removed genes incl. non-immune and unmapped IDs |
| Immune genes removed (HLA-D*, CCR1, PTPRC, GIMAP*, ...) | Confirmed | all absent from the curated column |

Net: P0 0, P1 0, P2 1 (ADV-002), P3 4 (ADV-001, 003, 004, 005).
Beyond static consistency, the only further check feasible without TCGA/CCLE/GEO data is gene-list
overlap (done above); every rho/P/AUC statistic remains uncheckable in this scope.
