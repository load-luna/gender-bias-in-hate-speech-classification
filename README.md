# Gender Bias in Hate Speech Classification

This repository contains the code for a bachelor's thesis on gender bias in BERT classifiers trained on Combined-3 and Founta-100k. The positive class includes hate speech and offensive language.

The study compares error rates across texts with male and female references and measures how predictions change when those references are swapped. The groups describe the language in a text, not the gender of its author.

The experiments compare a LoRA baseline with resampling, counterfactual data augmentation (CDA) and counterfactual logit pairing (CLP). A transfer experiment tests whether CDA and CLP also affect predictions for `he/she` when that pair is excluded from training swaps.

## Setup

The original training environment used Python 3.10.12 and PyTorch 2.1.1 with CUDA 12.1.

With PyTorch available in the active Python environment, install the remaining [dependencies](requirements.txt) from the repository root.

```bash
python -m pip install -r requirements.txt
```

In VS Code, open the repository with the Python and Jupyter extensions installed. Select the project environment as the notebook kernel.

## Explore saved results

The 40 runs include configurations, summaries, split assignments, training reports, prediction tables and evaluation metrics for all 240 checkpoints. Combined-3 also includes 20 selected LoRA adapters and their tokenizers. Founta-100k includes no trained weights. Checkpoint directories contain configuration and training metadata only. They cannot be used to resume training.

Paths in the shared metadata are relative. A summary's `run_dir` starts at the repository root. Checkpoint paths and split references start at the run directory. Checkpoint paths identify training steps even when the corresponding weights are omitted.

Use [visualize_results.ipynb](notebooks/visualize_results.ipynb) to plot performance and fairness from `results/thesis/models.csv` and `epochs.csv`. The prediction flip charts use the included swap matrices.

### Redacted predictions

The shared results contain predictions for **both Combined-3 and Founta-100k**. Neither raw dataset is included. All 1,020 prediction CSVs keep the original column names, row IDs, labels, predictions and scores. The source and swapped texts were replaced after evaluation.

| Placeholder | Meaning |
| --- | --- |
| `[REDACTED]` | Original text or a swap that left the text unchanged |
| `[REDACTED_CHANGED]` | A swap changed the text |

The distinction lets the [aggregation notebook](notebooks/aggregate_experiment_seeds.ipynb) identify changed pairs without the text. Nonempty lists of ambiguous terms in `swap_metadata.csv` are also masked. The [paired baseline predictions](results/3D_Combined/Seed_37/baseline/paired_predictions.csv) illustrate the format. The placeholders cannot be used to train a model or repeat inference.

New runs write unmasked predictions. Obtain the [source datasets](docs/datasets.md) for training and keep local outputs separate from the shared results.

### Data and model attribution

Combined-3 uses Mahmoud Abusaqer's [Combined Hate Speech Dataset](https://www.kaggle.com/datasets/mahmoudabusaqer/combined-hate-speech-dataset) (2025), listed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). It combines material from Waseem and Hovy, Impermium and Davidson et al. Founta-100k uses the [restricted dataset by Founta et al.](https://zenodo.org/records/3706866) from *Large Scale Crowdsourcing and Characterization of Twitter Abusive Behavior* (ICWSM 2018). We cleaned the texts, assigned reference groups and generated gender swaps before evaluation.

The adapters and classification heads were trained for this study using [Google BERT base uncased](https://huggingface.co/google-bert/bert-base-uncased). The base model and accompanying tokenizer are distributed under the [Apache License 2.0](licenses/Apache-2.0.txt). The base model weights are not bundled.

## Run experiments

Prepare the [datasets](docs/datasets.md) and run either script from the repository root. Both use seeds 37 and 73. The first run downloads `google-bert/bert-base-uncased` unless it is already cached.

**Main experiment** runs the baseline, three resampling strategies, CDA and three CLP weights.

```bash
python scripts/run_experiments.py --dataset both
```

**Transfer experiment** runs its own baseline, CDA and CLP (0.1) with and without `he/she` training swaps. All five variants receive the same targeted test.

```bash
python scripts/run_transfer.py --dataset both
```

Omit `--dataset both` for Combined-3 only or use `--dataset hatespeech_100k` for Founta-100k. Add `--plan-only` to preview either plan. The [training notebook](notebooks/run_experiments.ipynb) offers an interactive version of the main experiment.

The scripts are independent. Running both on both datasets trains 52 models because the transfer experiment repeats three controls per dataset and seed. The [original study](docs/experiments.md) reused those controls across 40 runs.

Each run writes its configuration, checkpoints and metrics to `results/<experiment>/run_NNN/`. Validation Macro-F1 determines which checkpoint is evaluated on the test set.

## Documentation

| Guide | Contents |
| --- | --- |
| [Architecture](docs/architecture.md) | Pipeline diagram, source modules and run outputs |
| [Datasets](docs/datasets.md) | Data sources, label mappings and fixed splits |
| [Experiments](docs/experiments.md) | Training settings and executable study plan |
| [Evaluation](docs/evaluation.md) | Group gaps, paired comparisons and seed aggregation |
| [Notebooks](docs/notebooks.md) | Notebook order, result folders and figure exports |
