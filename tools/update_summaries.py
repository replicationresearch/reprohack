# -*- coding: utf-8 -*-
"""Update ReproAI summaries from the independent review and publication-package reruns."""
import json, io, sys
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
S = {
"REPRO_CHECK_Miranda_2019_CancerStemness.md": "DeepSeek verified the nine alternative signatures, 109 curated genes and 201 cancer-testis entries. It flagged the S1A label, confirmed the final supplement and recorded that the source-cohort analyses were outside the package-only check.",
"REPRO_CHECK_Glosenberg_2019_PersonVocation.md": "DATA-ONLY deposit (OSF be5ja), static reimplementation. Sample and participant descriptives reproduce (81,445 / 74 countries), octant Correspondence Indices reproduce (r=0.998) and so does the H1 octant regression. P0: the RIASEC CI column of Appendix A (the DV of the only supported hypothesis, H1b) cannot be regenerated from the data (9/74 within 0.02); the printed values look like correct CIs attached to the wrong countries, and H1b disappears with the recomputed CIs. H2 not verifiable (needs O*NET).",
"REPRO_CHECK_Wald_2024_ClimbingLadder.md": "DeepSeek reproduced the reported Study 1 and Study 2 results from the cleaned deposit. It recorded the age-analysis sample correction in the final article and the limit on rerunning the Study 1 preprocessing.",
"REPRO_CHECK_Majeed_2021_BedtimeMusic_Sleep.md": "DeepSeek reproduced the headline frequentist results and found the published prose CI sign error. The original mediation table reproduced under mlma 6.1-1, and the later version changed the exploratory mediation results.",
"REPRO_CHECK_Kiss_Linnell_2024_BackgroundMusic_SustainedAttention.md": "REIMPLEMENTATION (raw data only on OSF 8u6bm; no analysis code posted). All directional conclusions reproduce. Thought-probe 'linear mixed model' coefficients are log-odds from a logistic model (reported df 6358 = N-2 follows the SPSS convention); this is a labelling issue, not an overstated effect (first-pass P1 retracted). P2 (7): LMM df/SE not reproducible, RT-exclusion count 1084 vs 345, swapped false-alarm SDs, a copy-pasted arousal->RT indirect effect, Exp 1 mediation cells that fail, and mediation CIs that ignore participant clustering (participant-level bootstrap CI includes 0).",
"REPRO_CHECK_Pennington_2020_WherestheWine.md": "DeepSeek reproduced the principal results and flagged the AUDIT threshold, model-fit changes, exploratory variance and exclusion counts under a whole-task accuracy rule. It did not recover the reported Table 1 reliability estimates in its trial checks.",
"REPRO_CHECK_Motka_2025_GoNoGo_Smoking.md": "FULL deposit (OSF rxu78). Live R re-run plus independent Python recompute: raw-to-merged chain and Tables 1-5 reproduce. P2: the headline General-CE 95% CI has a dropped minus sign (printed -6.39 to 1.66 next to p<0.001; correct -6.39 to -1.66). P3: bootstrap CI and p depend on the random seed, smoking-specific split-half reliability not reproduced (r=.39 vs claimed >=.609, method unknown), one SD cell differs (6.36 vs 6.39), a Matrix-version shim is needed for rlmer.",
"REPRO_CHECK_Kwon_Erola_2026_Meritocracy.md": "STATIC plus partial reimplementation (macro data and code logic). Individual-level ISSP 2009 data are registration-gated at GESIS, so the headline models could not be re-estimated; this is recorded as a scope limitation, not a defect. Country selection (32 countries / 8 excluded), Appendix A1 ranges and AIC patterns verify. P2: Table 1 significance stars understate significance in 7 cells versus Appendix A2. P3: Stata merge references the wrong filename, Figure 1 caption model label.",
"REPRO_CHECK_Ziegler_2024_Morals_MultiUnit.md": "DeepSeek reproduced principal results from the public replication archive. It flagged two median-split active shares and two appendix Wilcoxon tests, and did not rerun Table 4 columns 3–6.",
}
d = json.load(open('overview_table.json', encoding='utf-8'))
for r in d['rows']:
    report = r.get('repro_report')
    if report:
        r['report_path'] = f'reports/{report}'
    if report in S:
        r['summary'] = S[report]
d['audit_date'] = "2026-11-25 (independent review 2026-12-01, five publication-package reruns 2026-12-03)"
d['notes'] = ("Counts reflect the reports’ own severity classifications where supplied. "
              "The five publication-package reruns link to their previous versions.")
source_links = {
    'REPRO_CHECK_Miranda_2019_CancerStemness.md': 'https://pmc.ncbi.nlm.nih.gov/articles/PMC6500180/',
    'REPRO_CHECK_Wald_2024_ClimbingLadder.md': 'https://osf.io/w8e35/',
    'REPRO_CHECK_Majeed_2021_BedtimeMusic_Sleep.md': 'https://doi.org/10.25440/smu.21252285',
    'REPRO_CHECK_Ziegler_2024_Morals_MultiUnit.md': 'https://dare.uva.nl/id/4060e903-348b-4f8e-9a6d-460c9f65f241',
}
deepseek_severities = {
    'REPRO_CHECK_Miranda_2019_CancerStemness.md': dict(P0=0, P1=0, P2=1, P3=2),
    'REPRO_CHECK_Wald_2024_ClimbingLadder.md': dict(P0=0, P1=0, P2=1, P3=3),
    'REPRO_CHECK_Ziegler_2024_Morals_MultiUnit.md': dict(P0=0, P1=0, P2=2, P3=0),
    'REPRO_CHECK_Majeed_2021_BedtimeMusic_Sleep.md': None,
    'REPRO_CHECK_Pennington_2020_WherestheWine.md': None,
}
for r in d['rows']:
    report = r.get('repro_report')
    if report in deepseek_severities:
        r['severity_counts'] = deepseek_severities[report]
    if report in source_links:
        r['data'] = source_links[r['repro_report']]
json.dump(d, open('overview_table.json','w',encoding='utf-8'), ensure_ascii=False, indent=1)
print("updated")
