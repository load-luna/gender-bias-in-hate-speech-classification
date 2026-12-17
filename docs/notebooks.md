# Notebook guide

To recreate the thesis plots from the saved runs, execute the final aggregation section first, then the figure export section. If `results/thesis/models.csv` and `epochs.csv` already exist, you can start with the figure export.

| Notebook | Purpose |
| --- | --- |
| [its_analysis](../notebooks/its_analysis.ipynb) | Compare lexicon labels with BiasBios labels. Start the kernel in `notebooks/` because the first setup cell moves up one directory. |
| [run_experiments](../notebooks/run_experiments.ipynb) | Inspect and run the baseline and seven mitigation variants on Combined-3. See the [experiment guide](experiments.md) for the transfer comparison. |
| [bias_analysis](../notebooks/bias_analysis.ipynb) | Browse run CSVs, filter results and export LaTeX tables. |
| [aggregate_experiment_seeds](../notebooks/aggregate_experiment_seeds.ipynb) | Summarize selected runs or rebuild the thesis tables for both datasets in the final section. |
| [visualize_results](../notebooks/visualize_results.ipynb) | Explore metrics interactively or export figures from the aggregated CSVs. |

## Layout for thesis aggregation

New runs use `results/<experiment>/run_NNN/`. For the final aggregation section, place the **contents** of each run directly in `results/<dataset>/Seed_<seed>/<variant>/`. Use a separate working copy when reproducing existing results.

- Dataset folders are `3D_Combined` and `100k`. Each contains `Seed_37` and `Seed_73`.
- Main variants are `baseline`, `resampling_under`, `resampling_mean`, `resampling_over`, `cda`, `clp_001`, `clp_010` and `clp_100`. CLP suffixes correspond to 0.01, 0.1 and 1.0.
- Transfer variants are `mitigation_transfer/cda` and `mitigation_transfer/clp_010`.
- Both transfer variants and their regular comparators (`baseline`, `cda`, `clp_010`) need the `he/she` results under `pairs_only/`. For separate reevaluations, copy the `pairs_only/` subtree from the matching reevaluation.

Aggregation writes CSVs to `results/thesis/`. Figure export can overwrite files in `results/thesis/figures/` and selected PDFs in `thesis/img/` when that directory exists.
