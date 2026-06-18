# Data Folder

Use this folder carefully. The repository should contain only small synthetic samples and documentation.

Recommended layout:

```text
data/
├── sample/       # small synthetic data used by local scripts
├── raw/          # local-only raw files, ignored by Git
├── processed/    # local-only processed files, ignored by Git
└── external/     # local-only downloaded public datasets, ignored by Git
```

Do not commit real customer data, company exports, credentials, or large public datasets.

The first local demo uses:

```text
data/sample/credit_card_default_sample.csv
```
