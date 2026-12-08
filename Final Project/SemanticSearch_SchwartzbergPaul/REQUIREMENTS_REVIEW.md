# Final project requirement review

Paul Schwartzberg
Semantic Search with Embeddings
Reviewed 8 December 2026

This review follows `FinalProject_Requirements_e89.docx`, the supplied slide template and the assignment screenshots. The package remains a review draft until Paul completes his review, records the videos and adds both links.

| Requirement | Evidence or remaining work |
| --- | --- |
| Working notebook and saved HTML | Ten code cells executed without errors. The HTML includes the outputs and charts. |
| Code, sample data and output evidence | Helper code, all 500 selected passages, 250 questions, saved ranks, metrics and charts are included. |
| One-page Word abstract | `SemanticSearch_SchwartzbergPaul.docx` is one page. It gives the name, project, purpose, methods, results and limits. |
| Same abstract as report page one | The separately rendered abstract and report page one match. |
| Detailed Word report | `SemanticSearch_SchwartzbergPaul_report.docx` has 14 pages. Sections 1 to 12 cover the problem, data, methods, setup, code, evaluation, results, demo, limits and sources. |
| Complete setup and reproduction | Report section 5 starts with installing Python. It gives environment, package, kernel and notebook commands, expected outputs and troubleshooting. |
| Name and topic in header or footer | Both appear in the Word headers. Page numbers appear in the footers. |
| Report filename | The abstract base name is followed by `_report`. |
| PowerPoint with 10 to 20 slides | The deck has 20 slides with white backgrounds. |
| Standard cover | The supplied PowerPoint template provides the cover layout, crest, course details and typography. |
| Methods, demonstration and pros and cons | The deck includes both methods, an editable process diagram, three charts, two notebook snapshots, the live demonstration plan and limitations. |
| Speaker support | All slides have speaker notes. `15 minute youtube text.docx` is the current reading script. Its opening matches the first four abstract paragraphs. Two Word guides explain the recording plan. |
| Short video | Pending. The shared opening has about 209 spoken words and uses slides 1 to 3. Check that the final video is no longer than 2:00. |
| Long video | Pending. The script covers all 20 slides in about 14 to 15 minutes at a steady pace. It contains about 1,655 spoken words. Check the recorded duration. |
| Video URLs in required places | Pending entries appear in the abstract, report and final slide. Replace them with the actual URLs after upload. |
| Submission ZIP | `SemanticSearch_SchwartzbergPaul_Final.zip` contains the project files and stays below 30 MB. It excludes environments and model caches. |
| Separate uploads | Upload the notebook, HTML, abstract, report and PowerPoint separately, as well as the ZIP. |

## Findings from the review

The saved results reproduce the reported scores. BM25 finds the expected paragraph in the first five results for 190 of 200 questions. MiniLM does so for 189. Both succeed on 183 questions. BM25 succeeds on 7 more and MiniLM on 6 more. The small difference between their totals does not establish a general winner.

MiniLM represents text as lists of numbers called embeddings. The project uses the model as supplied, without further training. It finds passages for a person to read. A later RAG system could give those passages to an AI model to help write an answer. The current project does not generate answers.

The abstract, report, slides, recording guides and notebook explanations now define the main terms before using them. The notebook display now separates answer text, paragraph numbers, article titles and positions in the results. All ten code cells ran again. The search scores were unchanged, and the new measured times are used in the report, charts and slides. The progress-bar dependency is included and the warning was absent from the fresh run. The report retains the complete installation steps and explains the statistical check in section 7. The abstract matches the report's first page.

The optional manual review worksheet remains blank. No human rating or video URL has been invented. Original dataset questions and passages retain their source wording. The authored explanations, notes and documents have been checked for semicolons and em dashes.
