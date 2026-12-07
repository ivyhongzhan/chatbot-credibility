"""Join retained participants, messages and ratings in the study archive."""
import argparse
import csv
import hashlib
from collections import defaultdict
from pathlib import Path


def read(path):
    with path.open(encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream))


def token(prefix, value):
    return hashlib.sha256((prefix + ":" + value).encode()).hexdigest()[:20]


def nmi(root):
    folder = root / "data/raw/nmi_priming_candidate"
    parts = {x["pid"]: x for x in read(root / "data/development/pilot_v1/partitions.csv")}
    missing = {"", "nan", "none", "null", "n/a", "na", "redacted", "[redacted]", "removed"}
    for arm in ("GPT", "Eliza"):
        survey = {x["session_id"]: x for x in read(folder / f"{arm}_Survey.csv")[2:]}
        logs = defaultdict(list)
        for x in read(folder / f"{arm}_Chatlog.csv"):
            if x["user_content_post"].strip().lower() not in missing:
                logs[x["session_id_post"]].append(x["user_content_post"])
        for x in read(root / f"data/source_metadata/NMI_{arm}_Processed_Data.csv"):
            row = survey[x["session_id"]]
            pid = token(arm, row["Q71"])
            yield (arm, pid, row["assigned_group"], parts[pid]["within_fold"],
                   row["Q87_2"], "\n".join(logs[x["session_id"]]))


def micha(root):
    folder = root / "data/raw/micha_candidate"
    parts = {x["pid"]: x for x in read(root / "data/development/micha_repetition_v1/partitions.csv")}
    chats = defaultdict(set)
    for x in read(folder / "turns.csv"):
        chats[x["Submission id"]].add(x["chat_id"])
    turns = defaultdict(list)
    for x in read(folder / "turn_preprocessed.csv"):
        turns[x["chat_id"]].append(x)
    scale = ["Stimme überhaupt nicht zu", "Stimme eher nicht zu", "Stimme weder zu noch ab",
             "Stimme eher zu", "Stimme voll und ganz zu"]
    for row in read(folder / "user_raw.csv"):
        pid = token("MIcha", row["Submission id"])
        if pid in parts:
            chat, = chats[row["Submission id"]]
            ordered = sorted(turns[chat], key=lambda x: int(x["turn_id"]))
            yield ("MIcha", pid, row["condition"], parts[pid]["outer_fold"],
                   scale.index(row["cc_4"]) + 1,
                   "\n".join(x["user_utterance_english"].strip() for x in ordered))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    with args.output.open("x", encoding="utf-8", newline="") as stream:
        writer = csv.writer(stream)
        writer.writerow(["group", "pid", "condition", "fold", "rating", "text"])
        writer.writerows(nmi(args.archive))
        writer.writerows(micha(args.archive))
