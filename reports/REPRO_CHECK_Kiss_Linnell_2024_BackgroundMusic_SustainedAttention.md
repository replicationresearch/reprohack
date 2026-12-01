# ReproAI Reproducibility Report — Kiss & Linnell (2024)

**Engine:** ReproAI audit discipline (REPRO_STANDARDS.md v1)
**Rules:** §1 claim inventory (C1–C57), §2 primitive-source trace, §3 conventions, §4 no silent "cannot verify", §5 second-language recompute, §7 prose/figures/consistency, §8 self-audit, §9 P0–P3 rubric, §10 house output.
**Audit date:** 2026-11-25
**Package:** Kiss & Linnell (2024), *Sci Rep* 14:9485, doi:10.1038/s41598-024-60218-z. Data from OSF project (author OSF record); four `.xlsx` files: `Exp1_Raw_data.xlsx`, `Exp1_Music_tracks.xlsx`, `Exp2_Raw_data.xlsx`, `Exp2_Music_tracks.xlsx`. MD5s match the OSF record (8f58611a7108c286dcbffb0eb3b4f529, 59cc58291bb36292e9e05ab1be42d06e, 420e0c3076fdbd59d335826d9544d0bd, daa6a09a2ec95a1160a84b5b80839ef3). **No analysis code is posted on OSF — only data.**
**Mode:** Reimplementation from raw data (R/lme4 + Python/statsmodels), cross-checked in a second language. Live execution of author code not possible (no code posted).
**Host environment:** Windows; R 4.6.1 (2026-06-24, ucrt) with lme4 2.0.6, lmerTest 3.2.1, afex 1.5.1, emmeans 2.0.4. Python 3.8.10 with pandas 2.0.3, numpy 1.24.4, statsmodels 0.14.1, pypdf.
**Paper:** Kiss, A. & Linnell, K. J. (2024). *The role of mood and arousal in the effect of background music on attentional state and performance during a sustained attention task.* Scientific Reports 14(1):9485. (19-page PDF; no numeric tables — all statistics reported inline in the Results section.)

**Conventions matched (§3):** Primary IV = music present/absent. Coefficients re-coded as `music_absent = 1` for the music-absent condition to match the paper's sign convention. Thought-probe DV binary (each state vs all others). "Linear mixed models" per the paper's Methods (but see ADV-001: the thought-probe and false-alarm models behave as binomial/logit mixed models, as in SPSS GENLINMIXED); mediation per PROCESS v4.0 (SPSS), 5000 bootstrap samples, unstandardised indirect effects. The paper's df values for continuous models are Satterthwaite (fractional); its df for thought-probe models are integers (= N − k).

---

## Bottom line

| Severity | Count | IDs |
|----------|-------|-----|
| P0 blocker | 0 | — |
| P1 high | 0 | — |
| P2 medium | 7 | ADV-001, ADV-002, ADV-003, ADV-004, ADV-005, ADV-006, ADV-008 |
| P3 low | 1 | ADV-007 |

**Verdict.** The **direction and statistical significance of every headline result reproduce** from the raw data: in both experiments background music increases task-focus and external-distraction states, decreases mind-wandering and mind-blanking states, speeds reaction times, and is linked to more positive mood and higher subjective arousal; task-focus states are linked to faster RTs, more positive mood, and higher arousal than mind-wandering/mind-blanking states; and mood and arousal mediate the music effect on outcomes. Most point estimates reproduce closely (Exp 1 mood b = -0.476 and Exp 2 arousal b = -0.201 match exactly; Exp 1 arousal 0.185 vs 0.174 and Exp 2 mood 0.415 vs 0.435 differ by 0.011-0.020). **After independent re-verification (2026-12-01) no P0 or P1 finding remains.** The earlier P1 (thought-probe b "overstated about 5x") was retracted as a severity and interpretation error: the thought-probe and false-alarm coefficients are log-odds from binomial mixed models (SPSS GENLINMIXED-style, "reference category" wording, integer df = N - 2), which the paper mislabels "linear mixed models" (ADV-001, now P2). The mediation indirect effects, previously reported as 1.7-2x smaller than the paper, in fact **reproduce exactly** once the PROCESS runs are done as the paper states (OLS for mediators, logistic regression for the binary probe-level outcome, probe-level data): all six Exp 2 balance IEs match to 3 decimals, as do the Exp 1 MW-vs-ED IEs and the Exp 1 serial arousal-to-mood IE; only three Exp 1 MW-vs-TF cells (0.153, 0.126, 0.229) fail under that coding and instead match a mind-wandering-vs-all-other-states outcome (ADV-006). The remaining real issues are: continuous-LMM SEs/dfs not reproducible from the stated model (ADV-002); a reported RT-exclusion count (1084) that no threshold reproduces (data: 345; ADV-003); swapped Exp 2 false-alarm SDs, provable from the printed means (ADV-004); an arousal-to-RT indirect effect printed as +0.153 outside its own all-negative CI (ADV-005); and mediation CIs that rest on observation-level bootstrapping of 60 probes per participant (ADV-008).

---

## Independent reimplementation table

| Script | Re-implements | Manuscript exhibit / claim | Status |
|--------|---------------|----------------------------|--------|
| `prep_data.py` → `clean_1.csv` / `clean_2.csv` | Raw .xlsx → analysis data (probe/state/mood/arousal/RT, per-trial) | Design (340 trials/id; 60 probes; 30 no-go) | ✅ reproduced |
| `thought_full.R` / `thought_logistic.R` | Exp 1 thought-probe models (OLS, lmer, glmer) | C1–C4 | ⚠ log-odds, mislabelled (ADV-001) |
| `exp2_thought.R` | Exp 2 thought-probe glmer | C28–C31 | ⚠ log-odds, mislabelled "linear" (ADV-001) |
| `mood_search.R` / `mood_specs*.R` / `model_search2.R` | Exp 1 mood/arousal LMM (music effect) | C13, C16 | ⚠ SE/df (ADV-002) |
| `rt_specs.R` / `model_search2.R` | Exp 1 RT LMM (music effect) | C9 | ⚠ SE/df (ADV-002) |
| `descriptives.py` | Descriptives by condition (mood, arousal, RT, FA, state proportions); RT by state | C5–C8, C10, C14–C18, C33–C37, C38–C43 | ✅ / ≈ |
| `med_final.py` / `med_diff3.py` | Simple + serial mediation, participant-condition OLS (first pass; wrong level, superseded) | C19–C26 | superseded by `reverify_mediation_logit.py` |
| `reverify_mediation_logit.py` | PROCESS-style simple + serial mediation, probe-level, OLS mediators + logistic binary Y (re-verification) | C19–C26 | ✅ Exp 2 (6/6), Exp 1 ED (3/3) and serial a→m; ⚠ 3 Exp 1 MW-vs-TF cells (ADV-006) |
| `reverify_mediation_bootstrap.py`, `reverify_mediation_rt.py` | Obs-level vs participant-level bootstrap; probe-level RT mediation | C19, C24 | ✅ obs-level CI matches paper; ⚠ cluster CI includes 0 (ADV-008) |
| `reverify_thought_fa_logit.R`, `reverify_lmm.R`, `reverify_counts.py` | Pooled logit / glmer / LPM for probes and false alarms; additional LMM specifications; exclusion/SD counts | C1–C4, C9, C13–C18, C28–C31 | see ADV-001–004 |
| `check_mapping.py` / `explore_data*.py` | Raw→clean mapping and condition labels | Design, condition mapping | ✅ |

---

## Numerical reproducibility

Legend: ✅ identical at reported precision · ≈ close / methodologically explicable · ⚠ discrepant · ➖ not independently checkable (reason given).

### Thought-probe response — Experiment 1 (paper df = 6358)

| Quantity | Manuscript | Linear model (lmer (1|id)) | Logistic model (glmer (1|id)+(1|order)) | Verdict |
|----------|-----------|---------------------------|--------------------------------|---------|
| Task-focus b | −0.181 (SE 0.064, t −2.804) | −0.0362 (SE 0.011, t −3.34) | **−0.1944** (SE 0.058, z −3.36) | ⚠ log-odds, mislabelled "linear" (ADV-001) |
| Mind-wandering b | 0.437 (SE 0.066, t 6.634) | 0.0638 (SE 0.010, t 6.43) | **0.4078** (SE 0.063, z 6.44) | ⚠ log-odds, mislabelled "linear" (ADV-001) |
| External-distraction b | −0.454 (SE 0.077, t −5.910) | −0.0475 (SE 0.008, t −5.75) | **−0.4405** (SE 0.077, z −5.74) | ⚠ log-odds, mislabelled "linear" (ADV-001) |
| Mind-blanking b | 0.464 (SE 0.101, t 4.574) | 0.0198 (SE 0.005, t 3.94) | **0.4988** (SE 0.129, z 3.87) | ⚠ log-odds, mislabelled "linear" (ADV-001) |

The glmer logistic coefficients reproduce the paper's reported b closely (within 0.01-0.04 for the three main states, 0.035 for mind-blanking); the linear-probability coefficients do not. **The paper's reported b values are log-odds of a binomial mixed model, not linear-probability differences**, although the Methods call the models "linear mixed models" (ADV-001). Re-verification (2026-12-01): the integer df (6358 = 6360 probes - 2; Exp 2 4618 = 4620 - 2) and the "reference category" wording match the output of SPSS Generalized Linear Mixed Models, so the b/t/df triplet is *not* an impossible hybrid; SEs are slightly larger than lme4's Laplace SEs (0.064 vs 0.058), as expected from a different estimator. Pooled logit without random effects gives smaller b (TF -0.145), so the random intercept is needed to reach the paper's values.

### Thought-probe response — Experiment 2 (paper df = 4618)

| Quantity | Manuscript | Logistic model (glmer (1|id)+(1|order)) | Verdict |
|----------|-----------|--------------------------------|---------|
| Task-focus b | −0.382 | **−0.4061** (SE 0.069, z −5.86) | ⚠ log-odds, mislabelled "linear" (ADV-001) |
| Mind-wandering b | 0.741 | **0.7401** (SE 0.080, z 9.22) | ⚠ log-odds, mislabelled "linear" (ADV-001) |
| External-distraction b | −0.278 | **−0.2734** (SE 0.081, z −3.38) | ⚠ log-odds, mislabelled "linear" (ADV-001) |
| Mind-blanking | p = 0.397 (n.s.) | b = 0.143, z = 1.03, p = .30 (n.s.) | ≈ (both n.s.; p differs) |
| False alarm (no-go; add-on, ADV-001) | b = -0.270 (SE 0.093), t(2306) = -2.911, p = 0.004 | glmer b = 0.272 (SE 0.096) with absent = 1; linear-probability b = 0.050 | ⚠ log-odds, mislabelled "linear" (ADV-001) |

### Continuous LMMs (music effect on mood / arousal / RT)

| Quantity | Manuscript | Reimplementation (lmer (1|id)) | Verdict |
|----------|-----------|--------------------------------|---------|
| Exp 1 mood b | −0.476 (SE 0.028, t −17.129, **df 1366.863**) | **−0.4761** (SE 0.018, t −25.88, **df 6253**) | ⚠ b exact; SE/df differ (ADV-002) |
| Exp 1 arousal b | −0.174 (SE 0.026, t −6.615, df 1768.765) | −0.1852 (SE 0.020, t −9.18, **df 6253**) | ⚠ b 0.185 vs 0.174; SE/df differ (ADV-002) |
| Exp 1 RT b | 7.785 (SE 3.928, t 1.982, **df 7531.235**) | 7.571 (SE 3.147, t 2.406, **df 32493**) | ⚠ b close; SE/df differ (ADV-002) |
| Exp 2 mood b | −0.435 (SE 0.031, t −13.876, df 916.607) | −0.4152 (SE 0.020, t −21.27, **df 4542**) | ⚠ b 0.415 vs 0.435; SE/df differ (ADV-002) |
| Exp 2 arousal b | −0.200 (SE 0.032, t −6.227, df 1114.258) | −0.2009 (SE 0.023, t −8.90, **df 4542**) | ✅ b (0.201); SE/df differ (ADV-002) |
| Exp 2 RT b | 8.100 (SE 3.733, t 2.170, df 6109.310) | 8.109 (SE 3.020, t 2.68, df 25305; all RT 100-5000 ms incl. no-go FAs); 7.455 (SE 3.146, go trials only) | ⚠ b exact for all-RT; SE/df differ (ADV-002) |

Most point estimates (b) reproduce closely; Exp 1 mood (0.476) and Exp 2 arousal (0.201) match exactly, while Exp 1 arousal (0.185 vs 0.174) and Exp 2 mood (0.415 vs 0.435) differ by 0.011–0.020. The reported SEs and Satterthwaite dfs are **not** reproduced under the standard `(1|id)` model. See ADV-002.

### Descriptives and state relationships

| Quantity | Manuscript | Reimplementation | Verdict |
|----------|-----------|------------------|---------|
| Exp 1 mood present / absent | — | 3.449 / 2.973 | ✅ (matches b) |
| Exp 1 arousal present / absent | — | 3.062 / 2.876 | ✅ |
| Exp 1 TF / MW / EXT / MB present | — | 0.520 / 0.263 / 0.176 / 0.042 | ✅ (Fig. 3 direction) |
| Exp 1 TF / MW / EXT / MB absent | — | 0.484 / 0.326 / 0.129 / 0.061 | ✅ (Fig. 3 direction) |
| Exp 1 TF−MW RT diff | b = 48.328 | 43.0 ms | ≈ |
| Exp 1 TF−MB RT diff | b = 81.090 | 81.9 ms | ✅ |
| Exp 1 TF−MW mood diff | b = −0.496 | 0.496 | ✅ |
| Exp 1 TF−MW arousal diff | b = −1.131 | 1.131 | ✅ |
| Exp 2 TF−MW RT diff | b = 96.147 | 92.4 ms | ≈ |
| Exp 2 TF−MB RT diff | b = 60.584 | 58.3 ms | ≈ |
| Exp 2 TF−EXT RT diff | b = 77.100 | 75.3 ms | ≈ |
| Exp 2 TF−MW mood diff | b = −0.535 | 0.536 | ✅ |
| Exp 2 TF−MW arousal diff | b = −1.305 | 1.305 | ✅ |

### Mediation (Exp 1 and Exp 2) - re-verified 2026-12-01

Method (the paper's own: PROCESS v4.0 = OLS for mediators, **logistic regression for a binary outcome**): data at probe level (Exp 1 n = 6360, Exp 2 n = 4620; X = music absent coded 1, so signs equal the paper's when X is "present"), Y = mind-wandering (1) vs the comparison state (0), point estimate a x b (log-odds scale for b). Not a byte-for-byte PROCESS run (no bootstrap CIs reproduced here except RT, see ADV-008). Script: `reverify_mediation_logit.py`.

| Path | Manuscript IE | Reimplementation (MW vs TF subset / MW vs ED subset / MW vs all other states) | Verdict |
|------|---------------|--------------------------------------------------------------------------------|---------|
| Exp 1 mood -> MW vs TF | 0.153 (0.125-0.184) | 0.178 / - / **0.153** | ⚠ matches the "vs all" coding only (ADV-006) |
| Exp 1 mood -> MW vs ED | 0.064 | - / **0.063** / - | ✅ |
| Exp 1 arousal -> MW vs TF | 0.126 (0.087-0.167) | 0.192 / - / **0.126** | ⚠ matches the "vs all" coding only (ADV-006) |
| Exp 1 arousal -> MW vs ED | 0.018 | - / **0.018** / - | ✅ |
| Exp 1 serial mood->arousal, MW vs TF | 0.229 (0.199-0.262) | 0.319 / - / **0.229** | ⚠ matches the "vs all" coding only (ADV-006) |
| Exp 1 serial arousal->mood, MW vs TF | -0.029 (-0.043 to -0.016) | **-0.028** / - / -0.012 | ✅ (MW vs TF coding) |
| Exp 1 serial mood->arousal, MW vs ED | 0.041 | - / **0.041** / - | ✅ |
| Exp 2 mood -> MW vs TF / vs ED | 0.293 / 0.138 | **0.293** / **0.138** | ✅ |
| Exp 2 arousal -> MW vs TF / vs ED | 0.367 / 0.173 | **0.367** / **0.173** | ✅ |
| Exp 2 serial mood->arousal, MW vs TF / vs ED | 0.429 / 0.156 | **0.429** / **0.156** | ✅ |
| Exp 1 mood -> RT | IE = -10.297 (CI -15.445 to -5.283) | -10.14 (probe-level, RT 100-5000 ms); obs-level bootstrap CI -15.13 to -5.63 | ✅ |
| Exp 1 arousal -> RT | IE = 0.153 (CI -7.738 to -3.230) | -5.26 (probe-level) | ⚠ printed IE outside own CI (ADV-005) |
| Exp 2 mood -> RT / arousal -> RT | -13.335 / -8.699 | -11.47 / -7.38 | ≈ (about 14% smaller; exclusion/coding detail unspecified) |

**Correction to the first-pass note.** The first pass (participant-condition rows, OLS on proportion scores) produced IEs 1.7-2x smaller than the paper and led to the (now retracted) conclusion that the balance definition was unknowable. That was a model-level mismatch in my reimplementation, not a paper defect. The paper's mediation CIs also reproduce only under **observation-level** resampling (mood->RT: -15.13 to -5.63 vs paper -15.445 to -5.283); under a participant-level (cluster) bootstrap the same CI is -26.6 to +3.4 and includes 0 (ADV-008).

### Structural claims

| Quantity | Manuscript | Reimplementation | Verdict |
|----------|-----------|------------------|---------|
| RT exclusions | "in total 1084 data points" | Exp 1 = 268, Exp 2 = 77, **total = 345** | ⚠ (ADV-003) |
| Exp 2 false-alarm SDs | present SD = 0.452; absent SD = 0.473 | present SD = **0.473**; absent SD = **0.452** (and sqrt(p(1-p)) from the paper's own means 0.660/0.710 gives 0.474/0.454) | ⚠ swapped (ADV-004) |
| Sample sizes | 106 / 77 | 106 / 77 | ✅ |
| Counterbalance | 51/55; 38/39 | 51/55; 38/39 | ✅ |

---

## Findings

### P0 — none

### P1 — none
The earlier P1 (thought-probe b "~5x overstated") was retracted and re-filed as ADV-001 (P2); see the re-verification section.

### P2 — medium

#### ADV-001 — Thought-probe and false-alarm models are binomial (logit) mixed models described as "linear mixed models"; coefficients are log-odds
**What:** Methods and Results (paper lines 103, 107, 125) call the thought-probe and false-alarm analyses "linear mixed models" with a binary DV ("mind-wandering states were compared to all other states as the reference category"). The reported coefficients are log-odds, not probability differences. Exp 1 task-focus: reported b = -0.181 (SE 0.064); glmer(y ~ music_absent + (1|id) + (1|order), binomial) b = -0.194 (SE 0.058); the linear-probability coefficient is -0.036 (0.484 vs 0.520 raw). Likewise mind-wandering 0.437 vs glmer 0.408, external-distraction -0.454 vs -0.440, mind-blanking 0.464 vs 0.499; Exp 2 mind-wandering 0.741 vs 0.740, task-focus -0.382 vs -0.406, external-distraction -0.278 vs -0.273. The Exp 2 false-alarm coefficient b = -0.270 (SE 0.093) also is log-odds (glmer 0.272, SE 0.096; linear-probability difference 0.050; raw means 0.663 vs 0.713).
**Evidence:** `reverify_thought_fa_logit.R` (pooled logit, glmer, LPM for all states and false alarms in both experiments); df 6358 = 6360 probes - 2 and 4618 = 4620 - 2 (`reverify_counts.py`), which is the df convention of SPSS Generalized Linear Mixed Models (the authors use SPSS PROCESS elsewhere), so t(6358) with a log-odds b is not an impossible "hybrid". Re-verification correction: my first-pass claim that the effect is "~5x overstated" compared a log-odds coefficient with a linear-probability coefficient, which are on different scales; as log-odds the reported values are correct to within the estimator difference. Exp 2 mind-blanking: glmer p = .30 vs reported .397 (both n.s.).
**Why it matters:** A reader who takes "linear mixed model" literally will read b = -0.181 as a probability change (18 points; true raw change 3.6 points). It is a misdescribed method (house rubric P2), not a wrong number, and no conclusion changes. The estimator (software, link, approximation) is not stated, so the exact SEs/p-values cannot be matched.
**Suggested fix:** State that these are binomial (logit-link) generalized mixed models, name the software/estimation method, report odds ratios (e.g. exp(-0.181) = 0.83) or marginal probability differences, and relabel the false-alarm model likewise.

#### ADV-002 — Continuous-LMM reported SEs and Satterthwaite dfs are not reproducible; random-effect structure is under-specified
**What:** The paper says subjects and presentation order are entered as random effects (and time-on-task as a covariate), but the reported SEs/dfs do not match a standard `(1|id)` (or `(1|id)+(1|order)`, or `(1|id)+time-on-task`) model. For mood (Exp 1) the paper reports SE = 0.028, df = 1366.863; the standard `(1|id)` model gives SE = 0.018, df = 6253 (b is identical, -0.476). For RT (Exp 1) the paper reports df = 7531.235; the standard `(1|id)` model on the go trials gives df = 32493 (34736 including no-go false-alarm RTs). The point estimates reproduce; the inferential statistics do not.
**Evidence:** `mood_search.R`, `mood_specs2.R`, `mood_specs3.R`, `model_search2.R`, `rt_specs.R`, `mood_agg.R`, `arousal_check.R`, `exp2_mood.R`; re-verified with `reverify_lmm.R` (mood (1|id) -0.476/0.018/df 6253; + time-on-task + (1|order): same, df 6252; + (1|trial_number) or (1|time_on_task): df 6234-6253). Exp 2: mood -0.415 (SE 0.020, df 4542), arousal -0.201 (0.023), RT 8.109 (SE 3.020, all RTs; the paper reports 8.100, SE 3.733). None gives the paper's df = 1366.863 / 1768.765 / 7531.235 or its SEs (the paper's SEs are 1.25-1.6x lme4's). The paper's dfs are not a simple function of N. Exp 1 arousal (0.185 vs 0.174) and Exp 2 mood (0.415 vs 0.435) b differ by 0.011-0.020.
**Why it matters:** Direction and significance of the mood/arousal/RT effects reproduce, so conclusions stand, but the reported df and SE cannot be reproduced without a random-effect structure the paper does not specify. The Exp 1 RT effect is borderline in the paper (p = .047) and is p = .016 under lme4's SE, so its borderline status is itself estimator-dependent.
**Suggested fix:** Report the exact model formula (random slopes, nesting, aggregation level) and the software/df method. `(1|order)` on a 2-level between-subject factor is singular/degenerate and cannot be estimated as stated.

#### ADV-003 — Reported RT-exclusion count (1084) does not match the data (345)
**What:** The paper states "numbers below 100 ms or above 5000 ms were excluded (in total 1084 data points)" (line 124). From the raw data, RT observations outside [100, 5000] ms number **268** in Exp 1 (167 below, 101 above) and **77** in Exp 2 (64 + 13), total **345** (337 if only go trials are counted). About one third of the reported figure.
**Evidence:** `descriptives.py`, `reverify_counts.py`. Exp 1: 35111 RT obs; Exp 2: 25460 RT obs. A scan of alternative thresholds (lower 0.1-0.3 s, upper 1.5-10 s) over the pooled 60571 RTs found no combination yielding 1084 (within 40), so the figure is not explained by a plausible alternative criterion.
**Why it matters:** An internally inconsistent reported quantity about data loss. It does not change the RT models (the threshold is applied identically).
**Suggested fix:** Correct "1084" to the actual count (345) or state the criterion that produced it.

#### ADV-004 — Exp 2 false-alarm SDs are swapped between conditions
**What:** The paper reports for Exp 2 false alarms: music-present M = 0.660, SD = 0.452; music-absent M = 0.710, SD = 0.473 (line 137). From the raw no-go data, music-present is M = 0.663, **SD = 0.473**; music-absent is M = 0.713, **SD = 0.452**. The SDs are swapped.
**Evidence:** `descriptives.py`, `reverify_counts.py` (n = 1155 per condition). Independent of the raw data, the swap is provable from the printed means: for a binary variable SD = sqrt(p(1-p)), which is 0.474 for p = 0.660 and 0.454 for p = 0.710. Both means are also 0.003 below the raw-data values, a smaller unexplained offset.
**Why it matters:** A descriptive reporting error; the false-alarm effect (b = -0.270, p = .004) is unaffected.
**Suggested fix:** Swap the two SDs and reconcile the 0.003 mean offset.

#### ADV-005 — Exp 1 arousal-to-RT mediation IE is printed as +0.153, outside its own all-negative CI
**What:** The paper reports "IE = 0.153, 95% lower limit CI = -7.738, 95% upper limit CI = -3.230" (line 159). The indirect effect lies outside its own CI, which is entirely negative.
**Evidence:** Paper line 159. The value 0.153 is **identical to the Exp 1 mood-to-balance(MW vs TF) IE printed in the preceding mood paragraph (line 146)**, so it is most likely a copy-paste error, not merely a sign error as first stated. Probe-level reimplementation (`reverify_mediation_rt.py`): arousal-to-RT IE = -5.26 (X = present), which sits near the CI midpoint (-5.48); the first-pass participant-condition value was -4.28.
**Why it matters:** A self-contradictory reported value; the true IE is negative and about -5.
**Suggested fix:** Replace 0.153 by the correct negative IE (about -5.3 by this reimplementation; the authors have the PROCESS output).

#### ADV-006 — Three Exp 1 "MW vs TF" mediation IEs do not match their described outcome; they match a mind-wandering-vs-all-others outcome
**What:** Re-done at probe level with the paper's stated method (OLS mediators, logistic regression for the binary outcome), the Exp 1 MW-vs-ED IEs (0.063/0.018/0.041 vs 0.064/0.018/0.041), the Exp 1 serial arousal-to-mood IE (-0.028 vs -0.029) and all six Exp 2 IEs (0.293, 0.367, 0.429, 0.138, 0.173, 0.156) reproduce to 3 decimals. The Exp 1 mood-to-MW/TF IE (0.153), arousal-to-MW/TF IE (0.126) and serial mood-to-arousal IE (0.229) do **not** reproduce for the MW-vs-TF subset (0.178, 0.192, 0.319) but reproduce exactly (0.153, 0.126, 0.229) when the outcome is MW vs all other states (n = 6360 instead of 5064).
**Evidence:** `reverify_mediation_logit.py` (table in "Mediation" above).
**Why it matters:** The three Exp 1 headline cells were apparently computed with a different outcome coding than the one described and than the one used for Exp 2 and the other Exp 1 cells. Directions and significance are unaffected, but the stated outcome does not describe the numbers. This replaces the first-pass finding that the "balance" IEs were 1.7-2x larger than reproducible: that came from my wrong reimplementation level (participant-condition proportions with OLS), so the "balance definition unknown" scope limit is withdrawn.
**Suggested fix:** Verify the Exp 1 PROCESS outcome variables for these three runs and either re-run with the MW-vs-TF subset (expected 0.178, 0.192, 0.319) or correct the description.

#### ADV-008 (new) — Mediation bootstrap CIs rest on observation-level resampling of 60 probes per participant
**What:** PROCESS treats each of the 6360 (Exp 1) / 4620 (Exp 2) probes as independent, ignoring that they are nested in 106 / 77 participants. The paper's mood-to-RT CI (-15.445 to -5.283) is reproduced by an observation-level bootstrap (-15.13 to -5.63, 1000 resamples, probe-level data, RT 100-5000 ms), but a participant-level (cluster) bootstrap of the same estimate gives -26.6 to +3.4, which includes 0 (point estimate -10.14).
**Evidence:** `reverify_mediation_bootstrap.py` (seed 1, 1000 resamples; the first-pass `med_boot*.py` reached the same qualitative result with 5000 resamples on participant-condition rows).
**Why it matters:** The significance of the mediation claims (at least mood to RT, and plausibly the others) depends on the independence assumption, which a within-subject design violates; the CIs are anti-conservative. The earlier explanation that PROCESS's CI is narrower for an unspecified within-subject reason is withdrawn: it is simply the unclustered bootstrap. Only the RT path was re-bootstrapped; the logit-balance paths were not.
**Suggested fix:** Re-estimate the mediation with a multilevel model or cluster bootstrap, or state the independence limitation.

### P3 — low

#### ADV-007 — No analysis code posted; LMM and mediation are reimplementations
**What:** The OSF record ships only four `.xlsx` data files (verified MD5s) and no analysis script. All LMM and mediation statistics in the paper are therefore reimplementations from raw data, not a live execution of author code. The mediation (PROCESS v4.0, SPSS) in particular cannot be byte-compared.
**Evidence:** OSF record inspection (data only); `prep_data.py` built the analysis CSVs from the raw `.xlsx`.
**Why it matters:** The strongest reproducibility evidence (byte-level code reproduction) is unavailable. This is a documentation/availability gap, not a scientific error — the data are present and the effects reproduce in direction.
**Suggested fix:** Post the analysis code (R/SPSS) and the PROCESS syntax on OSF to enable byte-level verification.

---

## Independent re-verification (Claude, 2026-12-01)

Method: re-read the paper text (`extracted/paper_clean.txt`), re-ran counts, descriptives, lmer/glmer/glm models in R 4.6.1 and Python, and re-did the mediation at probe level with logistic outcomes and observation- vs participant-level bootstraps. No external site was contacted.

| Original item | Status | Evidence |
|---|---|---|
| ADV-001 (P1) thought-probe b are log-odds, "5x overstated", df inconsistent | **Corrected** (P1 -> P2) | Paper does say "linear mixed model" (lines 103, 107, 125): confirmed. b are log-odds: confirmed (glmer -0.194/0.408/-0.440/0.499 vs paper -0.181/0.437/-0.454/0.464). Retracted: "5x overstated" (scale mismatch) and "hybrid statistic" (df 6358 = 6360 - 2 is the SPSS GLMM df). Added: the Exp 2 false-alarm model (b = -0.270) is log-odds as well. Misdescribed method, no wrong number. |
| ADV-002 (P2) LMM SE/df not reproducible | **Confirmed** | mood b -0.476, SE 0.018, df 6253 vs paper SE 0.028, df 1366.863; extra specifications (trial-number and time-on-task random effects) did not help; added Exp 2 RT b = 8.109 vs 8.100. |
| ADV-003 (P2) 1084 vs 345 exclusions | **Confirmed** | 268 + 77 = 345 (337 go-only); no alternative threshold gives 1084. |
| ADV-004 (P2) Exp 2 FA SDs swapped | **Confirmed** | Raw: present 0.473, absent 0.452; also derivable from the paper's own means via sqrt(p(1-p)). |
| ADV-005 (P2) arousal IE sign | **Corrected** | Not only a sign: 0.153 duplicates the mood-to-MW/TF IE at line 146 (copy-paste). Reimplementation -5.26, inside the CI. |
| ADV-006 (P2) balance IEs 1.7-2x smaller, definition unknown | **Corrected** (reason and scope replaced) | Probe-level logistic PROCESS reproduces Exp 2 6/6, Exp 1 MW-vs-ED 3/3 and serial a to m exactly; only 3 Exp 1 MW-vs-TF cells fail, and they match MW-vs-all-others. The "1.7-2x" came from a wrong first-pass model. |
| ADV-007 (P3) no code posted | **Confirmed** | Only data files on OSF (per the original check; OSF not re-contacted). |
| Structural claims (N, counterbalance, design) | **Confirmed** | 106/77 participants, 6360/4620 probes. |
| Descriptive "Exp 2 mind-blanking p = .397 reproduces" | **Corrected** | glmer p = .30; both n.s. (now marked approximate). |
| New: ADV-008 (P2) | **New** | Observation-level bootstrap CI matches the paper; cluster bootstrap CI includes 0. |

Net change: P1 1 -> 0, P2 5 -> 7 (ADV-001 moved in, ADV-008 added), P3 1 -> 1. No P0.

---

## What this package already does right

1. **Raw primitive data are posted and intact.** All four `.xlsx` files download with MD5s matching the OSF record; per-trial data (RT, go/no-go, state probes, mood, arousal, presentation order) are all present and internally consistent.
2. **The design arithmetic is correct.** 340 trials/participant (2 conditions × 5 blocks × 34 trials), 60 thought probes (6/block), 30 no-go trials, N = 106/77, and the counterbalance (Exp 1 51/55; Exp 2 38/39) all reproduce.
3. **Every directional conclusion reproduces.** Background music increases task-focus and external-distraction states, decreases mind-wandering and mind-blanking, speeds RTs, and raises mood/arousal — in both experiments.
4. **The state relationships reproduce closely.** The RT-by-state (task-focus vs MW/MB/EXT), mood-by-state, and arousal-by-state raw differences match the reported b values (e.g. Exp 1 TF−MW arousal = 1.131 vs b = −1.131; TF−MB RT = 81.9 vs b = 81.090).
5. **The mood point estimate reproduces exactly.** b = −0.476 for the music effect on mood valence (Exp 1).
6. **The mood→RT mediation reproduces.** IE = −10.05 vs the paper's −10.297.

---

## What this audit does not guarantee

- **No author-code live execution.** No analysis code was posted; all models are reimplementations. The PROCESS v4.0 (SPSS) mediation is a port, not a byte-for-byte reproduction.
- **Mediation CIs.** Only point estimates (a x b) were reproduced for the logit-balance paths; their bootstrap CIs were not recomputed. Exp 2 RT mediation IEs reproduce only approximately (-11.5/-7.4 vs -13.3/-8.7). Serial-mediation RT IEs and the Exp 2 non-significant serial paths were not recomputed.
- **Estimator for the logit models.** The authors' software for the binomial mixed models is inferred (SPSS GENLINMIXED-like) from the df/wording, not documented in the paper; SEs and p-values of the logit models were therefore not reproduced exactly.
- **Figure 3 / Figure 4 embedded values.** No numeric tables exist; the figures' exact plotted values were not independently extracted.
- **Author Correction (doi 10.1038/s41598-024-61470-z)** is a reference-list/acknowledgements correction, not a data correction; it does not affect any reported statistic.

---

## Artifacts on disk

Working copy: `...\Psychology (cognitive)\Kiss Linnell 2024 Background music sustained attention\exec_check\`
- `claims_inventory.md` — approved claim inventory (C1–C57)
- `report\` — this report + JSON artifacts
- `clean_1.csv` / `clean_2.csv` — canonical analysis data (36040 / 26180 rows)
- `med_data_1b.csv` — participant-condition mediation data (Exp 1)
- `prep_data.py` — raw .xlsx → analysis data

Re-verification scripts (2026-12-01; run from this folder, they read `clean_1.csv`/`clean_2.csv`): `reverify_thought_fa_logit.R`, `reverify_lmm.R`, `reverify_counts.py`, `reverify_mediation_logit.py`, `reverify_mediation_rt.py`, `reverify_mediation_bootstrap.py`.

Verification scripts (temp, first pass): `thought_full.R`, `thought_logistic.R`, `exp2_thought.R`, `mood_search.R`, `mood_specs.R`, `mood_specs2.R`, `mood_specs3.R`, `mood_agg.R`, `mood_kr.R`, `model_search2.R`, `rt_specs.R`, `lmm_rt.R`, `lmm_thought.R`, `arousal_check.R`, `exp2_mood.R`, `descriptives.py`, `med_final.py`, `med_diff3.py`, `med_bal.py`, `med_boot.py`, `med_boot2.py`, `med_explore.py`, `med_prep.py`, `med_serial.py`, `check_mapping.py`, `explore_data*.py`.

---

## Console log

```
==== START (status: OK) ====
[ReproAI check] Kiss & Linnell (2024) — Background music, mood/arousal, sustained attention
Paper: Sci Rep 14:9485, doi:10.1038/s41598-024-60218-z
Engine: REPRO_STANDARDS.md v1 | Mode: reimplementation + 2nd-language cross-check
Environment: R 4.6.1 (lme4 2.0.6, lmerTest 3.2.1, afex 1.5.1, emmeans 2.0.4) |
  Python 3.8.10 (pandas 2.0.3, numpy 1.24.4, statsmodels 0.14.1)

[1] Data: 4 xlsx files downloaded, MD5s match OSF (Exp1 8f58611a..., Exp2 420e0c30...).
[2] Design verified: 340 trials/id, 60 probes/id (6/block), 30 no-go/id; N=106/77.
[3] Condition mapping verified: music_pa True=music-present (faster RT); order 51/55, 38/39.
[4] Thought-probe models: paper b values = LOG-ODDS (glmer matches: TF -0.194 vs -0.181,
     MW 0.408 vs 0.437, EXT -0.441 vs -0.454, MB 0.499 vs 0.464; Exp2 MW 0.7401 vs 0.741).
     Linear-probability effects are on a different scale (TF = -0.036). -> ADV-001 (first-pass '5-23x overstated' wording retracted, see [12])
[5] Continuous LMMs: mood b=-0.476 EXACT; but SE/df not reproducible (paper df=1366.863,
     model df=6253). Tested many RE structures + KR; none matched. -> ADV-002
     Point estimates: Exp2 mood -0.415 vs -0.435; Exp1 arousal -0.185 vs -0.174;
     Exp2 arousal -0.201 vs -0.200 (closest).
[6] RT exclusions: 268 (Exp1) + 77 (Exp2) = 345, vs paper "1084". -> ADV-003
[7] Exp2 false-alarm SDs swapped (present SD=0.473, absent SD=0.452; paper reversed). -> ADV-004
[8] Exp1 arousal->RT mediation: paper IE=0.153 but CI all-negative; actual IE=-4.28. -> ADV-005
[9] Mediation: mood->RT IE=-10.05 (paper -10.297) REPRODUCES; first-pass balance IEs 1.7-2x smaller (superseded: wrong model level, see [12]). -> ADV-006
     Participant-level bootstrap (5000): balance IEs SIG (mood->bal 0.085, CI 0.053-0.119;
     arousal->bal 0.058, CI 0.028-0.090; serial 0.135, CI 0.099-0.179); mood->RT CI wide (-28.6..9.1).
[10] No analysis code posted (OSF data only); PROCESS mediation is a port. -> ADV-007
[11] State relationships reproduce: RT/mood/arousal by state match paper b (e.g. TF-MW arousal=1.131).
[12] Re-verification 2026-12-01: ADV-001 re-filed P1 -> P2 (log-odds are a valid GLMM, mislabelled "linear";
     FA model also log-odds); ADV-005 0.153 = copy of mood->MW/TF IE; ADV-006 Exp 2 IEs 6/6 exact, Exp 1 ED 3/3 exact,
     3 Exp 1 MW/TF cells match MW-vs-all outcome; new ADV-008 (obs-level vs cluster bootstrap: -15.1..-5.6 vs -26.6..3.4).
[13] Verdict: P0=0, P1=0, P2=7, P3=1. All directional conclusions reproduce.
==== END (status: OK) ====
```
