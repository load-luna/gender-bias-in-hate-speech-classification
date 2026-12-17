# Reproducing the experiments

The study uses two [datasets](datasets.md), ten variants and training seeds 37 and 73. The [model](../configs/bert_lora.yaml) trains the classification head and LoRA adapters on BERT query and value projections. [Training](../configs/training.yaml) runs for six epochs with batch size 16, learning rate 5e-5 and 500 warmup steps.

| Variant | Training change |
| --- | --- |
| Baseline | Keep the original examples. |
| Resampling | Balance male and female counts within each class using the smaller count, mean or larger count. |
| Counterfactual data augmentation (CDA) | Add eligible swapped copies with the original class label. |
| Counterfactual logit pairing (CLP) | Add the mean absolute change in the binary logit margin to cross-entropy, weighted by 0.01, 0.1 or 1.0. |
| Mitigation transfer | Repeat CDA and CLP (0.1) with `he/she` excluded from training swaps only. Keep the original texts, full group lexicon and other eligible swaps. |

CDA and CLP skip training pairs containing grammatically ambiguous `her` or `his`. The counterfactual tests include these cases. CLP validation loss uses cross-entropy on originals only.

## Run the study

Run either script from the repository root. Both default to Combined-3. Use `--dataset hatespeech_100k` for Founta-100k or `--dataset both` for both datasets. Append `--plan-only` to inspect the runs without training.

| Script | Variants per seed | Runs per dataset |
| --- | --- | ---: |
| [run_experiments.py](../scripts/run_experiments.py) | Baseline, three resampling strategies, CDA, three CLP weights | 16 |
| [run_transfer.py](../scripts/run_transfer.py) | Baseline, regular CDA and CLP (0.1), transfer CDA and CLP (0.1) | 10 |

The original study reused the baseline, CDA and CLP (0.1) across comparisons. Running both scripts independently produces 52 runs for 40 distinct configurations. For aggregation, use the eight main variants and the two transfer variants marked `excluded`. The transfer script's `control` runs let you evaluate transfer independently.

## Evaluation

Every run includes full counterfactual testing and a targeted `he/she` test. For each dataset and seed, compare the targeted results in `pairs_only/` for all five variants of the transfer script.

**Saved study runs.** The original baseline, CDA and CLP (0.1) received their targeted tests separately. The saved Combined-3 undersampling and oversampling runs for seed 37 also have `run_test: false` because their test metrics were generated separately.

Use each run's `config.yaml` to identify the variant. The `hpNNN` index depends on the plan. Follow the [notebook guide](notebooks.md) to arrange outputs for aggregation.
