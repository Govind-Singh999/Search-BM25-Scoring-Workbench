# Search BM25 Scoring Workbench

**GOVIND AI LABS — Govind Singh Kushwah**

Rank a small fictional document collection with reproducible BM25 lexical relevance scores.

## Quick Start

Python 3.10+; standard library only.

```sh
python main.py examples/input.json
python -m unittest discover -s tests -v
```

## Scope and Limitations

Unicode word tokens, unique query terms, Okapi BM25 with positive Robertson IDF, caller-supplied k1 and b (example: 1.2 and 0.75). No embeddings, web search or hiring decisions. Ties sorted by ID.

## Research Context and Attribution

- [huggingface/sentence-transformers](https://github.com/huggingface/sentence-transformers) — register #31, reported license: Apache-2.0; research reference only.
- [facebookresearch/faiss](https://github.com/facebookresearch/faiss) — register #32, reported license: MIT; research reference only.
- [qdrant/qdrant](https://github.com/qdrant/qdrant) — register #33, reported license: Apache-2.0; research reference only.

Independently written with AI assistance. No upstream source, assets, models or datasets copied or bundled. Upstream licenses remain unchanged. Original contribution: MIT, as authorized by the repository owner.

## Verification

10 local tests passed, including CLI demo and malformed input. See TEST_REPORT.txt. Remote GitHub CI not verified.

Original contribution: MIT (see LICENSE). Upstream licenses and attribution remain unchanged.
