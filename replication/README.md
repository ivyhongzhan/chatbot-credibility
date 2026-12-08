# Replication Tables

GPT-3 and ELIZA participants rated perceived trustworthiness on a 1 to 7 scale; MIcha participants rated perceived credibility on a 1 to 5 scale. The two datasets are analyzed separately.

| File | Contents |
| --- | --- |
| `table_1.csv` | Dataset sizes, interaction counts, and survey items |
| `table_2.csv` | Rating distributions, message counts, and word counts |
| `table_3.csv` | Five MAE comparisons between the lexical ridge model and the training median |
| `table_4.csv` | Manual coding summary of 30 GPT-3 conversations |
| `table_5.csv` | Mean absolute error and root mean squared error across median, mean, and lexical models |
| `nmi_metrics.csv` | Evaluation metrics for GPT-3 and ELIZA across folds and motive conditions |
| `micha_metrics.csv` | Evaluation metrics for MIcha credibility and participant turn feedback |
| `paired_gains.csv` | Paired differences across rating outcomes in the GPT-3 and ELIZA dataset |

Run `python3 code/check_results.py` from the repository root to verify the Table 3 comparisons.

## Source datasets

- [GPT-3 and ELIZA study](https://doi.org/10.1038/s42256-023-00720-7)
- [MIcha dataset paper](https://doi.org/10.1145/3627508.3638330)
- [MIcha study](https://doi.org/10.1016/j.ijhcs.2025.103514)
