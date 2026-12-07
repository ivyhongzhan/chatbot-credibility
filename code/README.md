# Checking the main result

From the repository root, run:

    python3 code/check_results.py

I calculated improvement as the training-median model’s mean absolute error minus the lexical model’s mean absolute error. A positive value favors the lexical model. The script recalculates the five differences from the full-precision outputs and checks the labels and rounded values against Table 3. It uses the Python standard library.
