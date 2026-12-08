# Can User Messages Predict How Trustworthy or Credible a Chatbot Seems?

**Hong Zhan**  
Submitted to the *AEJMC Southeast Colloquium* (2026)

- **Analysis scripts**: [`code/`](./code/)
- **Aggregate tables & metrics**: [`replication/`](./replication/)

This repository contains the lexical prediction code and aggregate evaluation tables testing whether a user's own messages during a conversation improve out of sample predictions of perceived chatbot trustworthiness (GPT-3 and ELIZA datasets) and credibility (MIcha dataset) relative to a training median baseline.

## Quick check

Run the standard library verification check over the reported MAE comparisons in Table 3:

```bash
python3 code/check_results.py
```

See [`code/README.md`](code/README.md) and [`replication/README.md`](replication/README.md) for script usage and table descriptions.
