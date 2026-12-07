"""Refit the lexical model on participant-level inputs and the original folds."""
import argparse
import csv
from pathlib import Path

import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import Ridge


def fit_split(rows, train, test, alphas, clip):
    vectorizer = TfidfVectorizer(ngram_range=(1, 2), min_df=2,
                                 max_features=3000, sublinear_tf=True)
    x = vectorizer.fit_transform([rows[i]["text"] for i in train])
    z = vectorizer.transform([rows[i]["text"] for i in test])
    ratings = [float(rows[i]["rating"]) for i in train]
    for alpha in alphas:
        pred = Ridge(alpha=alpha, solver="lsqr").fit(x, ratings).predict(z)
        yield alpha, np.clip(pred, 1, 7) if clip else pred


def evaluate(rows, group, held):
    micha = group == "MIcha"
    ratings = np.array([float(row["rating"]) for row in rows])
    conditions = np.array([row["condition"] for row in rows])
    folds = np.array([int(row["fold"]) for row in rows])
    outer = conditions if held else folds
    grid = [0.01, 0.1, 1, 10, 100]
    errors, baseline = [], []
    for k, key in enumerate(sorted(set(outer))):
        train, test = np.flatnonzero(outer != key), np.flatnonzero(outer == key)
        if held:
            inner = conditions[train]
        else:
            rng = np.random.default_rng((20261106 if micha else 20261105) + k)
            inner = np.empty(len(train), dtype=int)
            for condition in sorted(set(conditions[train])):
                indices = sorted(np.flatnonzero(conditions[train] == condition),
                                 key=lambda i: rows[train[i]]["pid"])
                rng.shuffle(indices)
                inner[indices] = np.arange(len(indices)) % 3
        loss = dict.fromkeys(grid, 0.0)
        for part in sorted(set(inner)):
            validation = train[inner == part]
            for alpha, pred in fit_split(rows, train[inner != part], validation, grid, not micha):
                loss[alpha] += np.abs(pred - ratings[validation]).sum()
        best = min(grid, key=lambda a: (loss[a], a if micha else -a))
        _, pred = next(fit_split(rows, train, test, [best], not micha))
        errors.extend(abs(pred - ratings[test]))
        baseline.extend(abs(np.median(ratings[train]) - ratings[test]))
    return np.mean(baseline), np.mean(errors)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    args = parser.parse_args()
    with args.input.open(encoding="utf-8", newline="") as stream:
        data = list(csv.DictReader(stream))
    for group, n in [("GPT", 160), ("Eliza", 150), ("MIcha", 120)]:
        rows = [row for row in data if row["group"] == group]
        if len(rows) != n or len({r["pid"] for r in rows}) != n:
            raise ValueError(f"Expected {n} distinct participants in {group}")
        for held in ([False] if group == "MIcha" else [False, True]):
            median, model = evaluate(rows, group, held)
            print(group, "held condition" if held else "fivefold",
                  f"median={median:.4f} text={model:.4f} gain={median-model:+.4f}")
