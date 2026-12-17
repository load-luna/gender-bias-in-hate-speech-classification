"""Build experiment configurations without loading models or starting training."""

from copy import deepcopy
from itertools import combinations, product
from pathlib import Path

from .config_manager import ExperimentConfig


def _set_value(values, path, value):
    """Apply an override in place using a dotted configuration path."""
    parts = path.split(".")
    target = values
    for part in parts[:-1]:
        if part not in target or not isinstance(target[part], dict):
            raise ValueError(f"Unknown config path: {path}")
        target = target[part]
    if parts[-1] not in target:
        raise ValueError(f"Unknown config path: {path}")
    target[parts[-1]] = deepcopy(value)


def build_experiment_plan(
    *, name, config_files, methods, combine_methods=False,
    include_baseline=True, seeds=(42,), run_test=False,
    overrides=None, hyperparameters=None, method_hyperparameters=None,
    mitigation_dir="configs/mitigation",
):
    """Build named run configurations without starting training.

    Args:
        name: Prefix shared by all runs in the plan.
        config_files: Model, training, evaluation and dataset YAML paths
            passed to ExperimentConfig.from_files.
        methods: Unique mitigation names matching YAML file stems.
        combine_methods: Include all nonempty combinations in addition
            to individual methods.
        include_baseline: Add one variant without mitigation.
        seeds: Distinct training seeds shared by all variants.
        run_test: Enable final test evaluation for each run.
        overrides: Fixed values keyed by dotted configuration paths.
        hyperparameters: Shared paths mapped to lists of candidate values.
        method_hyperparameters: Per-method grids for active methods only.
        mitigation_dir: Directory containing the mitigation YAML files.

    Returns:
        A list of (run name, ExperimentConfig) pairs for run_experiment.
        Each variant expands into all candidate combinations and seeds.

    Raises:
        ValueError: Methods, seeds, paths or candidate lists are invalid,
            active grids conflict or no variant was selected.

    Example:
        With a baseline, CDA and CLP as separate variants, three CLP
        weights and two seeds give (1 + 1 + 3) * 2 = 10 runs when there
        is no other grid.
    """

    # 1. Validate inputs before loading files. Only the dedicated arguments
    # may set training.seed and evaluation.run_test.
    if isinstance(methods, str) or any(not isinstance(m, str) for m in methods):
        raise ValueError('methods must be a list of names, e.g. ["cda", "clp"]')
    if len(set(methods)) != len(methods) or "baseline" in methods:
        raise ValueError("Use unique method names and include_baseline for baseline")
    seeds = list(seeds)
    if not seeds or len(set(seeds)) != len(seeds):
        raise ValueError("Provide at least one seed, without duplicates")
    overrides = overrides or {}
    hyperparameters = hyperparameters or {}
    method_hyperparameters = method_hyperparameters or {}
    reserved = {"training.seed", "evaluation.run_test"}
    for grid in [hyperparameters, *method_hyperparameters.values()]:
        for path, candidates in grid.items():
            if not isinstance(candidates, list) or not candidates:
                raise ValueError(f"{path}: provide a non-empty list of candidates")
            if any(value == previous for i, value in enumerate(candidates)
                   for previous in candidates[:i]):
                raise ValueError(f"{path}: duplicate candidates")
    for mapping in [overrides, hyperparameters, *method_hyperparameters.values()]:
        if reserved.intersection(mapping):
            raise ValueError("Set seed and run_test using seeds and run_test")

    # 2. The empty tuple represents the baseline. Combinations preserve
    # the supplied method order and never generate permutations.
    variants = [()] if include_baseline else []
    sizes = range(1, len(methods) + 1) if combine_methods else [1]
    variants += [combo for size in sizes for combo in combinations(methods, size)]
    if not variants:
        raise ValueError("Select methods or enable include_baseline")

    # 3. Resolve each variant independently so inactive methods contribute
    # neither settings nor extra runs to the baseline.
    experiments = []
    for combo in variants:
        mitigation_files = [Path(mitigation_dir) / f"{m}.yaml"
                            for m in (combo or ("baseline",))]

        # Always load the transfer settings so their paths can be overridden.
        # The file disables pair exclusion by default.
        mitigation_files.append(
            Path(mitigation_dir) / "held_out_gender_terms.yaml"
        )

        base = ExperimentConfig.from_files(**config_files, mitigations=mitigation_files)
        values = base.to_dict()
        for path, value in overrides.items():
            _set_value(values, path, value)

        # 4. Grid values override fixed settings. Active method grids replace
        # shared candidates at the same path and must agree with each other.
        grid = dict(hyperparameters)
        active_method_grid = {}
        for method in combo:
            for path, candidates in method_hyperparameters.get(method, {}).items():
                if path in active_method_grid and active_method_grid[path] != candidates:
                    raise ValueError(f"Conflicting method grids for {path} in {combo}")
                active_method_grid[path] = candidates
        grid.update(active_method_grid)

        # 5. Number candidate combinations within each variant. With no grid,
        # product() yields one empty combination, so each seed still runs.
        variant = "_".join(combo) or "baseline"
        for index, candidates in enumerate(product(*grid.values()), start=1):
            for seed in seeds:
                # Each run owns its nested settings, including mutable values.
                resolved = deepcopy(values)
                for path, value in zip(grid, candidates):
                    _set_value(resolved, path, value)
                resolved["training"]["seed"] = seed
                resolved["evaluation"]["run_test"] = run_test
                experiments.append((
                    f"{name}_{variant}_hp{index:03d}_seed{seed}",
                    ExperimentConfig(resolved, list(base.sources)),
                ))
    return experiments


def experiment_plan_rows(experiments):
    """Flatten resolved settings so all values are visible before training."""
    def flatten(mapping, prefix=""):
        """Convert nested settings into dotted keys for the experiment overview."""
        result = {}
        for key, value in mapping.items():
            path = f"{prefix}.{key}" if prefix else key
            if isinstance(value, dict):
                result.update(flatten(value, path))
            else:
                result[path] = value
        return result

    return [{"experiment": name, **flatten(config.to_dict())}
            for name, config in experiments]
