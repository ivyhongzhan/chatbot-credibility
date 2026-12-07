# Replication materials

I kept the two studies separate because they asked different questions. Participants in the GPT-3 and ELIZA groups rated whether the agent was trustworthy on a seven-point scale. MIcha participants rated whether the agent seemed credible on a five-point scale.

| File | Contents |
| --- | --- |
| table_1.csv | Interaction records and survey items |
| table_2.csv | Rating distributions, message counts and word counts |
| table_3.csv | Five comparisons of the lexical model with the training median |
| table_4.csv | Single-reader coding of 30 GPT-3 conversations |
| table_5.csv | Absolute and squared-error summaries for the median, mean and lexical models |
| nmi_metrics.csv | Model results for GPT-3 and ELIZA, including the held-out motive conditions |
| micha_metrics.csv | Model results for MIcha credibility and turn-level feedback aggregated by participant |
| paired_gains.csv | Within-participant differences between outcome-specific improvements in the first study |

The numbered CSVs follow the manuscript tables. The metrics files retain the precision used in the analysis. In paired_gains.csv the subtraction is trustworthiness minus the comparison outcome. The paper describes the effectiveness advantage in the opposite direction, so its estimates have the opposite sign and the interval endpoints change order.

To check Table 3, run `python3 code/check_results.py` from the repository root. The intervals use fixed out-of-fold predictions. These files support checking the reported aggregate comparisons. Refitting the models requires the source conversations, survey records and participant splits.

## Source studies

- [GPT-3 and ELIZA motive-priming study](https://doi.org/10.1038/s42256-023-00720-7)
- [MIcha dataset paper](https://doi.org/10.1145/3627508.3638330)
- [MIcha behavior-change study](https://doi.org/10.1016/j.ijhcs.2025.103514)
