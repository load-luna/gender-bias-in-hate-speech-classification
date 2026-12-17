# Reading the results

The checkpoint with the highest validation Macro-F1 supplies the final test predictions. `checkpoint_summary.csv` and `checkpoint_evaluations/` show how performance and fairness evolve across epochs. Fairness does not influence checkpoint selection.

## Test metrics

| Output within a run | Interpretation |
| --- | --- |
| `normal/performance_metrics.csv` | Use Macro-F1 over all original test texts for overall performance. |
| `normal/female_minus_male_gaps.csv` | For class 1, subtract the male rate from the female rate. A positive FPR gap means more false positives per negative example in the female group. |
| `swapped/` | Classification metrics after replacing gender references, using the original task labels. |
| `counterfactual/counterfactual_fairness_metrics.csv` | Mean Change averages the swapped probability minus the original probability. The CTF gap averages the absolute differences. |
| `counterfactual/counterfactual_summary.csv` | The flip rate counts changed predictions divided by all pairs in the group. A flip creates a new error or corrects an existing one. |
| `pairs_only/` | Targeted swaps for the mitigation transfer comparison. |

For the main CTF gap, select class 1 and `all_with_gender_terms`. This includes ties. The `all` group also includes texts without matches. Directions such as `male_to_female` start from the original text group.

## Comparing variants

1. Compute signed TPR and FPR gaps per seed. The worst-case equalized odds distance is the larger of their absolute values.
2. For each dataset and variant, report the mean and sample standard deviation across seeds 37 and 73. Compute changes against the matching baseline within each seed first.
3. For the Pareto front, average absolute gaps across seeds before comparing variants. A variant is dominated if another has at least as high a Macro-F1 and at most as large a gap, with one strict improvement.

The paired bootstrap intervals in the score exports describe uncertainty within a run. They are separate from the variation across training seeds. See the [notebooks](notebooks.md) for aggregation and plots.
