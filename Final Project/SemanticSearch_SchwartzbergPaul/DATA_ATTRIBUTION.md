# Data and model attribution
The distributed passages and questions are a selected subset of SQuAD v1.1 development data by Pranav Rajpurkar, Jian Zhang, Konstantin Lopyrev and Percy Liang (2016), based on Wikipedia articles.

Dataset project: https://rajpurkar.github.io/SQuAD-explorer/
Source JSON: https://rajpurkar.github.io/SQuAD-explorer/dataset/dev-v1.1.json
License for the SQuAD excerpts: Creative Commons Attribution ShareAlike 4.0, https://creativecommons.org/licenses/by-sa/4.0/
Changes: selected and reorganized paragraphs and questions, removed duplicate answer strings, retained original text and source titles, and added project splits and local document IDs. The included dataset derivative retains CC BY-SA 4.0. These terms apply to dataset excerpts, not automatically to separately authored code.
Wikipedia article names are in each document's title field. Source article links can be constructed as https://en.wikipedia.org/wiki/ plus the title; the dataset reflects the historical source text and the live article may have changed.

Embedding model: sentence-transformers/all-MiniLM-L6-v2, Apache-2.0. Model card: https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2 . Revision 1110a243fdf4706b3f48f1d95db1a4f5529b4d41. Downloaded model weights are not distributed in the project ZIP.

BM25 implementation: https://github.com/dorianbrown/rank_bm25 (Apache-2.0).
The project was developed with Codex assistance. Review the submitted code and explanations and comply with course disclosure requirements.
