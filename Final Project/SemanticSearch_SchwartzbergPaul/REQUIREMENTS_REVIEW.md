# Final project requirement review

Paul Schwartzberg
Semantic Search with Embeddings
Reviewed 8 December 2026

This review follows `FinalProject_Requirements_e89.docx`, the supplied slide template and the assignment screenshots. The package remains a review draft until Paul completes his review, records the videos and adds both links.

| Requirement | Evidence or remaining work |
| --- | --- |
| Working notebook and saved HTML | The notebook retains its ten executed code cells and saved results. Its code is unchanged by this revision. The HTML was regenerated after the explanations and displayed source code were updated. |
| Code, sample data and output evidence | Helper code, all 500 selected passages, 250 questions, saved ranks, metrics and charts are included. |
| One-page Word abstract | `SemanticSearch_SchwartzbergPaul.docx` is one page. It gives the name, project, purpose, methods, results and limits. |
| Same abstract as report page one | The separately rendered abstract and report page one match. |
| Detailed Word report | `SemanticSearch_SchwartzbergPaul_report.docx` has 14 pages. Sections 1 to 12 cover the problem, data, methods, setup, code, evaluation, results, demo, limits and sources. |
| Complete setup and reproduction | Report section 5 starts with installing Python. It gives environment, package, kernel and notebook commands, expected outputs and troubleshooting. |
| Name and topic in header or footer | Both appear in the Word headers. Page numbers appear in the footers. |
| Report filename | The abstract base name is followed by `_report`. |
| PowerPoint with 10 to 20 slides | The deck has 20 slides with white backgrounds. |
| Standard cover | The supplied PowerPoint template provides the cover layout, crest, course details and typography. |
| Methods, demonstration and pros and cons | The deck includes coloured diagrams, three editable charts and four saved notebook examples. It explains both methods, the demonstration and the limits of the comparison. |
| Speaker support | All slides have speaker notes. `15 minute youtube text.docx` is the current reading script. Its opening matches the first four abstract paragraphs. Ten slides have one click reveal each, marked in the script. Two Word guides explain the recording plan. |
| Short video | Pending. The shared opening has about 216 spoken words and uses slides 1 to 3. Check that the final video is no longer than 2:00. |
| Long video | Pending. The script covers all 20 slides in about 14:41 at 120 words per minute, including planned pauses. It contains about 1,621 spoken words. Check the recorded duration. |
| Video URLs in required places | Pending entries appear in the abstract, report and final slide. Replace them with the actual URLs after upload. |
| Submission ZIP | `SemanticSearch_SchwartzbergPaul_Final.zip` contains the project files and stays below 30 MB. It excludes environments and model caches. |
| Separate uploads | Upload the notebook, HTML, abstract, report and PowerPoint separately, as well as the ZIP. |

## Findings from the review

The saved results reproduce the reported scores. BM25 finds the expected paragraph in the first five results for 190 of 200 questions. MiniLM does so for 189. Both succeed on 183 questions. BM25 succeeds on 7 more and MiniLM on 6 more. The small difference between their totals does not establish a general winner.

MiniLM represents text as lists of numbers called embeddings. It uses the supplied model without further training. This project finds passages for a person to read. A RAG system could use BM25, MiniLM or another search method to find passages. A separate language model would then write an answer from those passages. This project tests the search step.

The notebook separates answer text, paragraph numbers, article titles and search positions. The saved ranks were checked against the reported totals. This revision changes explanations, code comments and presentation, not the search calculations or data. The notebook keeps the results and timings from its recorded run. Its displayed search function now includes the comments from search_core.py. The requirements include ipywidgets, which supplies the notebook progress bar.

Every page of the five Word documents was rendered and inspected. The abstract remains one page, and its rendered page matches the report's first page exactly. The report has 14 pages and retains the installation steps. The reading script has six pages. The PowerPoint was opened and rendered in PowerPoint. Its charts and embedded pictures were checked. Playback checks confirmed one reveal on each of the ten animated slides. The saved web deck was also checked as a static preview.

The optional manual review worksheet remains blank. No human rating or video URL has been invented. Original dataset questions and passages retain their source wording. The authored explanations, notes and documents have been checked for semicolons and em dashes.
