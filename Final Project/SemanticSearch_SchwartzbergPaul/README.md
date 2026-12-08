# Semantic Search with Embeddings
Paul Schwartzberg | CSCI E-89 | Final project topic 4 | Fall 2026

## Open the completed demonstration
Open `SemanticSearch_SchwartzbergPaul.html` in a browser. It contains saved results and embedded charts. No installation or model download is needed to read it. Search results in this HTML are recorded outputs, not live Python.

## Run the notebook
The recorded run used Python 3.12.10 on Windows 11. Report section 5 covers installation from the Python download through the first notebook run. Extract the project ZIP first. Open a terminal in the extracted project folder and run:

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install --timeout 180 torch==2.6.0 --index-url https://download.pytorch.org/whl/cpu
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m ipykernel install --user --name semantic-search-e89 --display-name "Semantic Search E89"
.\.venv\Scripts\python.exe -m notebook SemanticSearch_SchwartzbergPaul.ipynb
```

Choose the Semantic Search E89 kernel and Run All. Expect the first run to download a pretrained model, then build the indexes. CPU is sufficient. The code requests four PyTorch threads and does not train or fine-tune weights. The frozen 500-passage sample is included, so there is no dataset download during the normal run. A model download needs internet on the first run. Dependencies and model downloads are much larger than the small submission archive.

To try a query, change `QUERY` in section 10 and run that cell after the earlier cells. Read the retrieved passages. A high score does not prove an answer exists in this corpus.

To export an updated HTML after saving the notebook:
```powershell
.\.venv\Scripts\python.exe -m nbconvert --to html --embed-images SemanticSearch_SchwartzbergPaul.ipynb
```

The package pins primary dependencies. `environment-lock.txt` records all packages from the tested Windows environment. Other operating systems may require different platform packages. The exact model revision and dataset hash appear in `data/manifest.json`.

## Main artifacts

| Artifact | File |
| --- | --- |
| Executed notebook | [Notebook](SemanticSearch_SchwartzbergPaul.ipynb) |
| Saved browser copy | [HTML](SemanticSearch_SchwartzbergPaul.html) |
| One-page abstract | [Word abstract](SemanticSearch_SchwartzbergPaul.docx) |
| Detailed report | [Word report](SemanticSearch_SchwartzbergPaul_report.docx) |
| Twenty slides with speaker notes | [PowerPoint](SemanticSearch_SchwartzbergPaul.pptx) |
| Short video plan and script | [Two-minute guide](SemanticSearch_SchwartzbergPaul_2min_Recording_Guide.docx) |
| Long video plan and script | [Long guide](SemanticSearch_SchwartzbergPaul_15min_Recording_Guide.docx) |
| Submission package | [ZIP](SemanticSearch_SchwartzbergPaul_Final.zip) |
| Requirement review | [Review](REQUIREMENTS_REVIEW.md) |

The Word abstract is also the report's first page. The report and abstract are separate files because the assignment requires separate uploads. The slide cover follows `FinalProject_PPT_Template_e89.pptx`. All 20 slides have white backgrounds. The first three slides support the short video.

## Supporting files

- Notebook and matching HTML: tutorial, executed comparisons and search demo.
- `search_core.py`: retrieval, ranking, evaluation and reproducibility functions.
- `data/benchmark.json`: all 500 passages and 250 project questions, split into 50 development and 200 evaluation questions.
- `data/manifest.json`: selection procedure and predeclared comparison.
- `data/pilot_excluded_sha256.json`: hashes of the 500 pilot passages excluded from this project sample.
- `prepare_dataset.py`: optional reconstruction from the public source. Normal notebook runs use the included frozen sample.
- `results/`: metrics, query-level ranks, examples and environment details.
- `results/human_review_template.csv`: blank worksheet for manual inspection. It is not evidence that a human review has occurred.
- `visualizations/`: notebook charts and two snapshots of saved demonstration outputs.

## Interpretation
BM25 found the expected paragraph in the first five results for 190 of 200 questions. MiniLM did so for 189. Both succeeded on 183 questions, with 7 extra successes for BM25 and 6 for MiniLM. The totals are close, but their individual successes differ.

MiniLM turns each text into a list of numbers called an embedding, then compares the lists to find related meaning. The model is used without further training. Both methods return passages for a reader to inspect.

The score checks for the paragraph identified by SQuAD. Another passage may also answer correctly but receive no credit. Short passages, unclear questions, shared article topics and possible overlap with MiniLM's earlier training limit broader conclusions. No search settings were chosen to improve the evaluation score.

## Submission
Submit the notebook, HTML, one-page abstract, detailed Word report and PowerPoint separately as instructed, plus the project ZIP. Do not include `.venv`, model caches or a full downloaded dataset. The complete submission must stay below 30 MB. The separate abstract is also the first page of the report.

Paul must record/upload the two videos and replace pending URLs in the abstract, report and final slide. The short video must be no longer than two minutes. The longer guide plans 13 minutes and 50 seconds, including the demonstration. Check the actual duration after recording. Both video links remain pending.
