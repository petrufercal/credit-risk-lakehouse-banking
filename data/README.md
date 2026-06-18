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

The recommended local and Databricks demo uses:

```text
data/sample/credit_card_default_1y_3650.csv
```

This file is synthetic and contains 3,650 rows across one full year.

The tiny starter file is:

```text
data/sample/credit_card_default_sample.csv
```
