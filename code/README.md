# Analysis code

I used each participant’s messages to predict their rating of the chatbot. The five comparisons in Table 3 use the same text representation: unigrams and bigrams weighted by TF-IDF.

| Script | What it does |
| --- | --- |
| [prepare_participants.py](prepare_participants.py) | Joins each retained participant’s messages, survey rating and original fold assignment. |
| [fit_credibility.py](fit_credibility.py) | Fits the vocabulary on training messages, selects the ridge penalty by inner validation, and predicts ratings for held-out participants. Prints the text and training-median MAEs. |
| [check_results.py](check_results.py) | Recalculates the five published MAE differences from the aggregate files in this repository. |

With a copy of this repository, run:

    python3 code/check_results.py

To refit the models from the study archive, run:

    python3 code/prepare_participants.py /path/to/study-archive participants.csv
    python3 code/fit_credibility.py participants.csv

The second workflow needs the source data and the original participant fold files. The input paths are listed in the preparation script. Keep participants.csv local: it contains conversation text and individual ratings. The fit uses NumPy 2.0.2 and scikit-learn 1.6.1. The aggregate check uses only the Python standard library.

GPT-3 and ELIZA each have two evaluations: fivefold and held-out motive condition. MIcha has one fivefold evaluation. Positive gain means that reading the user’s messages reduced mean absolute error.
