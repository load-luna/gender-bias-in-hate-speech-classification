# Datasets

Place the original files under `data/raw/`. Paths are relative to the repository root. Obtain restricted data from the provider under the applicable access terms.

| Source | File or directory | Raw records | Use |
| --- | --- | ---: | --- |
| [Combined-3](https://www.kaggle.com/datasets/mahmoudabusaqer/combined-hate-speech-dataset) | `3DatasetsCombined.csv` | 48,049 | Binary `class` column and `text` |
| [Founta-100k](https://zenodo.org/records/3706866) | `hatespeech_text_label_vote_RESTRICTED_100K.csv` | 99,996 | Text, majority label and votes, parsed from the right |
| [BiasBios](https://huggingface.co/datasets/asaillenfest/bias_in_bios) | `BiasBios/{train,dev,test}.pkl` | 393,423 | Check the group assignment procedure only |

Only load pickle files from a trusted source.

## Labels

Both [dataset configurations](../configs/datasets/) use **1** for harmful content, including offensive language, and **0** for the remaining texts. Combined-3 exports class 1 as `hateful` and Founta-100k as `harmful`. Compare by class ID. Founta maps `abusive` and `hateful` to 1, `normal` and `spam` to 0.

The lexicon counts repeated matches in each cleaned text. The larger count determines `male` (0) or `female` (1). A positive tie gives `equal` (2) and zero matches give `none` (3). These labels describe references in the text, not the author's identity.

## Fixed splits

Before splitting, the pipeline removes empty Founta texts and excludes pairs if either version exceeds 512 tokens. [Split generation](../src/data/splits.py) keeps identical cleaned texts together and stratifies by task class. Seed 42 fixes the split across training runs.

| Dataset | Train | Validation | Test | Directory under `data/processed/splits/` |
| --- | ---: | ---: | ---: | --- |
| Combined-3 | 28,794 | 4,827 | 14,402 | `3D_combined/` |
| Founta-100k | 60,352 | 9,645 | 29,611 | `hatespeech_100k_binary/` |

Reuse `split_assignments.csv` and `metadata.json` together. Each run stores a copy of the metadata as `split_metadata.json`. Use a separate split directory if the input or split settings change.
