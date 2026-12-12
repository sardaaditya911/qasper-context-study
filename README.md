# Structured Markdown Knowledge Representation as an Alternative Context Engineering Strategy for Enterprise Question Answering

Aditya Jagdish Sarda · MSc Artificial Intelligence and Machine Learning · December 2026

[Evaluation dataset](data/eval) · [Source code](src) · [Presentation](presentation)

This dissertation compares BGE-M3 dense retrieval and structured Markdown section selection within a known scientific paper. Both systems use the same 200 questions, 159 papers and evidence caps of 1,000, 2,000 and 4,000 tokens. Document identification is outside the study.

## Reproduce the analysis offline

Use Python 3.12.4 and NumPy 2.2.6. Download the repository and run the following in its root.

    python -I -B reproduce.py

This checks 1,200 saved predictions against the pinned [Ai2 evaluator](https://github.com/allenai/qasper-led-baseline/blob/afd0fb96bf78ce8cd8157639c6f6a6995e4f9089/scripts/evaluator.py), recomputes the paired statistics and 10,000 paper-cluster bootstrap samples, then verifies usage totals. The calculation uses recorded evidence coverage and judge scores. No credentials are needed.

## Reading the code

- [Dense retrieval](src/system_a.py) and [Markdown selection](src/system_b.py) share the [document processor](src/common_document.py).
- [Evaluation](src/evaluation.py) calculates official Answer F1 and evidence coverage. [Settings](config/evaluation.g2-j3.json) contain generation and supplementary judge instructions. Validation amendment A02 removed the local justification length limit and used the first valid judgment.
- [Analysis](src/study_analysis.py) reports Markdown minus dense retrieval. Family-adjusted intervals apply to Answer F1 only.
- [Results](results/cells.csv) contain six paired conditions. The saved usage totals exclude one timed-out request with unknown billing.
- Study entry points, development utilities and tests are archived for inspection. Live runs require separate model assets, private ledgers and authorization settings excluded here. Use only the offline command above for reproduction.
