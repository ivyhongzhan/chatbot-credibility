# Analysis Code

These scripts predict each participant's post conversation rating of a chatbot from the participant's own messages, using TF-IDF unigrams and bigrams with ridge regression.

| Script | Purpose |
| --- | --- |
| [`prepare_participants.py`](prepare_participants.py) | Joins each participant's messages, survey rating, and fold assignment from the source study archives. |
| [`fit_credibility.py`](fit_credibility.py) | Fits the TF-IDF vocabulary on training folds, tunes the ridge penalty via inner validation, and evaluates mean absolute error on held out participants against the training median. |
| [`check_results.py`](check_results.py) | Verifies the five MAE comparisons in Table 3 from the aggregate CSVs in `replication/`. |

Verify Table 3 using only the Python standard library:

```bash
python3 code/check_results.py
```

Refit models from local copies of the source datasets (NumPy 2.0.2 and scikit-learn 1.6.1):

```bash
python3 code/prepare_participants.py /path/to/study-archive participants.csv
python3 code/fit_credibility.py participants.csv
```

Keep `participants.csv` local because it contains individual conversation text. GPT-3 and ELIZA each include fivefold cross validation and evaluation across motive conditions; MIcha includes fivefold cross validation. Positive gain indicates lower mean absolute error than the training median.
