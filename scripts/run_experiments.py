"""Run the baseline and seven mitigation variants from run_experiments.ipynb."""

import argparse
import os
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
SEEDS = [37, 73]
DATASETS = ("3D_combined", "hatespeech_100k")

# Keep the training and test settings fixed across variants.
OVERRIDES = {
    "tokenization.max_length": 512,
    "tokenization.overlength_policy": "filter_pairs",
    "training.epochs": 6,
    "evaluation.validation_fairness": True,
    "evaluation.test_pairs": [["he", "she"]],
    "mitigation.held_out_gender_terms.pairs": [["he", "she"]],
    "mitigation.held_out_gender_terms.enabled": False,
}
HYPERPARAMETERS = {"training.learning_rate": [5.0e-5]}
METHOD_HYPERPARAMETERS = {
    "resampling": {"mitigation.resampling.strategy": ["under", "mean", "over"]},
    "clp": {"mitigation.clp.clp_lambda": [0.01, 0.1, 1.0]},
}


def build_plan(dataset):
    """Prepare eight variants per seed for one dataset."""
    from src.experiments.plan import build_experiment_plan

    config_files = {
        "model": "configs/bert_lora.yaml",
        "training": "configs/training.yaml",
        "evaluation": "configs/evaluation.yaml",
        "dataset": f"configs/datasets/{dataset}.yaml",
    }
    # Each method uses only its own grid. The baseline uses no mitigation.
    return build_experiment_plan(
        name=f"full_run_{dataset}",
        config_files=config_files,
        methods=["resampling", "cda", "clp"],
        combine_methods=False,
        include_baseline=True,
        seeds=SEEDS,
        run_test=True,
        overrides=OVERRIDES,
        hyperparameters=HYPERPARAMETERS,
        method_hyperparameters=METHOD_HYPERPARAMETERS,
    )


def main():
    """Show the plan and run each configuration unless only a preview was requested."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dataset", choices=(*DATASETS, "both"), default=DATASETS[0])
    parser.add_argument("--plan-only", action="store_true", help="List runs without training.")
    args = parser.parse_args()

    # Resolve relative YAML and data paths from the repository root.
    os.chdir(REPO)
    sys.path.insert(0, str(REPO))
    datasets = DATASETS if args.dataset == "both" else (args.dataset,)
    experiments = [run for dataset in datasets for run in build_plan(dataset)]
    for name, _ in experiments:
        print(name)
    if args.plan_only:
        return

    from src.experiments.run import run_experiment

    for name, config in experiments:
        print(f"Starting {name}", flush=True)
        result = run_experiment(config, name, results_root=REPO / "results")
        print(f"Completed: {result['run_dir']}", flush=True)


if __name__ == "__main__":
    main()
