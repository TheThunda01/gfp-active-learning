# Did the combined rule help more on distant GFP variants?

A rule that combines uncertainty and diversity was expected to help most on the more distant green fluorescent protein (GFP) variants. The [analysis plan](PLAN.md#outcomes-and-sign-conventions) posed two questions. The archived results at 384 labels answer them differently.

| Question | Result in these four runs |
| --- | --- |
| Which rule had the lowest mean error on distant variants? | [Diversity alone](results/learning_summary.csv), with a root mean squared error (RMSE) of 1.1428. |
| Did the combined rule improve on random selection more at a distance? | [Two runs favored distant variants and two favored local variants](results/distance_benefit_contrast.csv). The average difference favored the local set by 0.0293 RMSE units. |

The four-rule comparison reused observations from a public benchmark. The original random and combined results were already available when the plan was written. The [run metadata](results/run_metadata.json) records the fingerprint of that plan.

## The comparison

All four policies use the same four seeds, the same 64 starting labels within each seed, the same budgets up to 384 labels, and the same coarse descriptors and random forest. The new policies isolate the components of the existing hybrid:

| Policy | Selection rule |
| --- | --- |
| Random | Uniform sampling from the remaining pool. |
| Uncertainty-only | Highest tree-prediction disagreement; no diversity selection. |
| Diversity-only | Greedily choose the sequence whose closest labeled or already selected sequence is farthest away in aligned Hamming distance (the fraction of differing residues); no model score. |
| Combined | The unchanged original rule: uncertainty shortlist of four times the batch size, then greedy diversity within it. |

## The result at 384 labels

Lower RMSE is better. Values are mean ± sample SD across four acquisition seeds on the same fixed observations, in the source's log-brightness units.

| Policy | Local RMSE | Distant RMSE |
| --- | ---: | ---: |
| Random | 0.7715 ± 0.0096 | 1.1651 ± 0.0632 |
| Uncertainty-only | 0.7535 ± 0.0235 | 1.1897 ± 0.0380 |
| Diversity-only | 0.7699 ± 0.0093 | 1.1428 ± 0.0111 |
| Combined | 0.7570 ± 0.0162 | 1.1799 ± 0.0406 |

Relative to random selection, the combined rule lowered mean RMSE by 0.0146 on the local set and raised it by 0.0148 on the distant set. The table shows the benefit on each set and the difference between them. A negative benefit means that the combined rule had higher error.

| Starting seed | Local benefit | Distant benefit | Distant minus local |
| --- | ---: | ---: | ---: |
| [11](https://thethunda01.github.io/gfp-active-learning/#evaluation=distant_test&sample=11) | +0.0317 | +0.0367 | +0.0050 |
| [29](https://thethunda01.github.io/gfp-active-learning/#evaluation=distant_test&sample=29) | +0.0067 | −0.0719 | −0.0786 |
| [47](https://thethunda01.github.io/gfp-active-learning/#evaluation=distant_test&sample=47) | +0.0212 | +0.0748 | +0.0536 |
| [83](https://thethunda01.github.io/gfp-active-learning/#evaluation=distant_test&sample=83) | −0.0012 | −0.0985 | −0.0973 |

The mean difference is **−0.0293**. Differences and means use the [unrounded values](results/distance_benefit_contrast.csv). The runs share evaluation records, so the four rows describe this comparison only.

The [original plan](PLAN.md#outcomes-and-sign-conventions) defines the calculation below.

```math
\begin{aligned}
B_{r,s} &= \mathrm{RMSE}_{\mathrm{random},r,s} - \mathrm{RMSE}_{\mathrm{combined},r,s}, \\
\Delta_s &= B_{\mathrm{distant},s} - B_{\mathrm{local},s}.
\end{aligned}
```

Here, $`r`$ is the evaluation role (local or distant), $`s`$ identifies the acquisition seed, and $`B_{r,s}`$ is the combined policy's improvement over random selection. A positive $`\Delta_s`$ means a larger improvement on the distant set. The [shortlist comparison](../shortlist_review/README.md#what-happened-to-prediction-error) uses a different baseline and sign. It subtracts diversity-only RMSE from combined RMSE.

Tree disagreement (the spread of individual tree predictions) had substantially weaker Spearman rank association with absolute error distantly than locally. For the combined policy, the mean association was **0.5496 locally** and **0.0688 distantly**. Each association was computed within one policy, seed, budget and evaluation role before averaging. This is not calibration or a probability of being wrong.

The [first-shortlist case study](../shortlist_review/README.md) follows the four runs from their shared starting state. It shows which diversity-only choices remained eligible, which choices both rules actually made, and how prediction error changed after the first batch. The evaluation uses this historical GFP subset and related sequences.

The two panels share an error scale. Each policy has a distinct line and marker, and the bands span one standard deviation across the four seeds.

![Four-policy learning curves](results/learning_curves.png)

## Reproduce and inspect

From the repository root:

```sh
python -m unittest discover -s experiments/uncertainty_ablation/tests -v
python -m experiments.uncertainty_ablation --output-dir reproduced-results/uncertainty-ablation
```

The explicit output directory keeps this rerun separate from the recorded ablation in `experiments/uncertainty_ablation/results/`. Reusing an output directory replaces its generated files.

The [full report](results/report.md) includes paired seeds and uncertainty/error diagnostics. [Learning curves](results/learning_curves.csv) preserve every seed/budget/policy result; [query history](results/query_history.csv) preserves all 6,144 selected record IDs and revealed labels. [Acquisition overlap](results/acquisition_overlap.csv), [paired differences](results/paired_final.csv), and the [distance contrast](results/distance_benefit_contrast.csv) make the comparisons reconstructable. [Final predictions](results/final_predictions.csv.gz) contain 19,200 evaluation predictions, tree spreads and absolute errors. [Run metadata](results/run_metadata.json) records the fixed plan, split fingerprints, model settings and hashes.

The focused tests check component isolation, shared starts, historical selectors, independence from evaluation/unrevealed outcomes, and the direction counts in the report. The full run also verifies that original random/combined acquisition orders and scores reproduce, and that the [original file fingerprints](baseline_files.json) remain unchanged.

The [assumptions](../../docs/assumptions.md) explain the fixed budgets, model, shortlist and inference limits. The [glossary](../../docs/glossary.md) defines the remaining technical terms. The [dated review](../../docs/review-2026-10-20.md) explains the one-day difference between the plan and the review record.

This experiment reuses the [original data attribution](../../DATA_LICENSE.md), [measurement background](../../docs/biology-and-concepts.md) and [model limitations](../../docs/methods.md). No new sequences, assays, calibrated uncertainty, or model tuning were introduced.

The saved report and chart were redrawn from the recorded summary and contrast tables. In the run metadata, `code_sha256` identifies the original calculation and `render_code_sha256` identifies the code that redrew these two files.
