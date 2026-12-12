# QASPER v0.3 · Frozen evaluation sample

[200 questions](inputs/questions.jsonl) · [Sample manifest](annotations/selection_manifest.json) · [Evaluation references](annotations/evaluation_references.jsonl) · [Original dataset](https://huggingface.co/datasets/allenai/qasper)

Derived from the public validation split of QASPER by Dasigi et al. (2021), [A Dataset of Information-Seeking Questions and Answers Anchored in Research Papers](https://aclanthology.org/2021.naacl-main.365/), distributed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). This subset is filtered and restructured for paired evaluation. It retains paper and question identifiers for joining to the original papers. The complete article texts remain at the original source.

All 159 selected papers exceed 4,000 tokens in three representations. Sampling used seed 20261206 and a two-question limit per paper. Keep annotations separate from retrieval and generation.
