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

To try a query, change `QUERY` in section 10 and run that cell after the earlier cells. Read the retrieved passages. Each method returns five matching paragraphs. Open them to check for the fact you asked for. The program can return poor matches when the collection has no answer.

To export an updated HTML after saving the notebook:
```powershell
.\.venv\Scripts\python.exe -m nbconvert --to html --embed-images SemanticSearch_SchwartzbergPaul.ipynb
```

The package pins primary dependencies. `environment-lock.txt` records all packages from the tested Windows environment. Other operating systems may require different platform packages. The exact model version and a data fingerprint appear in `data/manifest.json`. These details identify what was used and help detect changes. They are not speed scores. If an open kernel still reports IProgress not found after installing the requirements, restart it. The requirements include the missing `ipywidgets` component.

## Main artifacts

| Artifact | File |
| --- | --- |
| Executed notebook | [Notebook](SemanticSearch_SchwartzbergPaul.ipynb) |
| Saved browser copy | [HTML](SemanticSearch_SchwartzbergPaul.html) |
| One-page abstract | [Word abstract](SemanticSearch_SchwartzbergPaul.docx) |
| Detailed report | [Word report](SemanticSearch_SchwartzbergPaul_report.docx) |
| Twenty visual slides with animations and speaker notes | [PowerPoint](SemanticSearch_SchwartzbergPaul.pptx) |
| Short video plan and script | [Two-minute guide](SemanticSearch_SchwartzbergPaul_2min_Recording_Guide.docx) |
| Shared opening and full reading script | [15 minute YouTube text](15%20minute%20youtube%20text.docx) |
| Long video recording plan | [Long guide](SemanticSearch_SchwartzbergPaul_15min_Recording_Guide.docx) |
| Submission package | [ZIP](SemanticSearch_SchwartzbergPaul_Final.zip) |
| Requirement review | [Review](REQUIREMENTS_REVIEW.md) |

The Word abstract is also the report's first page. The report and abstract are separate files because the assignment requires separate uploads. The slide cover follows `FinalProject_PPT_Template_e89.pptx`. All 20 slides have white backgrounds. Use slides 1 to 3 for the short video. The first four paragraphs of the abstract are the shared opening in `15 minute youtube text.docx`. For the long video, read that opening again, then continue through slides 4 to 20. The Word script is the current reading text. The PowerPoint notes contain the same narration, with timing cues and report references.

Use PowerPoint Slide Show for recording. Ten slides have one click reveal each. The script marks exactly where to click and what will appear. Do not read these cues aloud. The web preview shows the completed visuals without these animations. At 120 words per minute, the full script and planned pauses take about 14:41. Rehearse once to check your own pace.

## Supporting files

- Notebook and matching HTML: tutorial, executed comparisons and search demo.
- `search_core.py`: commented functions for searching, ranking, checking results and recording the run.
- `data/benchmark.json`: the 500 paragraphs and 250 questions. Each question includes its expected answer and the paragraph number containing it. For every question, both methods search the 500 paragraphs. The program then checks where the recorded answer paragraph appears. The 50 practice questions and 200 comparison questions follow these steps. The practice scores are shown separately. Only the 200-question scores appear in the main charts. Neither run trains or changes the search methods.
- `data/manifest.json`: selection procedure and predeclared comparison.
- `data/pilot_excluded_sha256.json`: fingerprints used to check the original sample selection. The earlier trial and its folders are not needed to run the notebook.
- `prepare_dataset.py`: optional reconstruction from the public source. Normal notebook runs use the included frozen sample.
- `results/`: metrics, query-level ranks, examples and environment details.
- `results/human_review_template.csv`: blank worksheet for manual inspection. It is not evidence that a human review has occurred.
- `visualizations/`: notebook charts and four pictures of saved demonstration outputs.

## Interpretation
BM25 found the expected paragraph in the first five results for 190 of 200 questions. MiniLM did so for 189. Both succeeded on 183 questions, with 7 extra successes for BM25 and 6 for MiniLM. The totals are close, but their individual successes differ.

MiniLM turns each question and paragraph into an embedding, a compact numerical summary of meaning. It compares these summaries to find related text. The model is used without further training. Both methods return passages for a reader to inspect.

The score checks for the paragraph identified by SQuAD. Another passage may also answer correctly but receive no credit. Short passages, unclear questions, shared article topics and possible overlap with MiniLM's earlier training limit broader conclusions. No search settings were chosen to improve the evaluation score.

## Submission
Submit the notebook, HTML, one-page abstract, detailed Word report and PowerPoint separately as instructed, plus the project ZIP. Do not include `.venv`, model caches or a full downloaded dataset. The complete submission must stay below 30 MB. The separate abstract is also the first page of the report.

Paul must record/upload the two videos and replace pending URLs in the abstract, report and final slide. The short video must be no longer than two minutes. The full Word script targets 14 to 15 minutes at a steady reading pace, with short pauses. It can be presented entirely from the slides. Check the actual duration after recording. Both video links remain pending.
