# Experiment pipeline

[Datasets](datasets.md) · [Experiments](experiments.md) · [Evaluation](evaluation.md) · [Notebooks](notebooks.md)

[build_experiment_plan](../src/experiments/plan.py) expands YAML settings, overrides and parameter grids into named configurations. [run_experiment](../src/experiments/run.py) executes one configuration at a time.

```mermaid
flowchart TD
    A[Clean text and assign groups] --> B[Check original and swapped lengths]
    B --> C[Load or create fixed splits]
    C --> D[Training data]
    D --> E[Baseline, resampling, CDA or CLP]
    E --> F[Fine-tune BERT with LoRA]
    F --> G[Select checkpoint by validation Macro-F1]
    C -->|Validation| G
    G --> H[Optional test evaluation]
    C -->|Test| H
```

| Module | Responsibility |
| --- | --- |
| [Data](../src/data/) | Load local files, assign labels and preserve split membership. |
| [Mitigation](../src/mitigation/apply.py) | Prepare training examples and record changes. |
| [Training](../src/training/) | Configure the model, loss and checkpoint selection. |
| [Evaluation](../src/evaluation/pipeline.py) | Score originals, swapped texts and saved checkpoints. |

Each execution creates `results/<experiment>/run_NNN/`. Check `status.json` first. Use `config.yaml` for the effective settings, `training_rows.csv` and `mitigation_report.json` for the training data, and `summary.json` for the outcome. The selected adapter is saved in `model/` and epoch checkpoints in `checkpoints/`.
