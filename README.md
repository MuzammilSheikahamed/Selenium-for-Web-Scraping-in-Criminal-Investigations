# Email Checker — Controlled Portfolio Demo

**Inspired by the 2025 academic project _Leveraging Selenium for Web Scraping in Criminal Investigations_ by Muzammil S.**

This branch contains an **AI-assisted portfolio adaptation**, not the author's original `Email_Check.py`. It uses fictional fixture records and local HTML for safe engineering exercises; it does not contact external login or recovery services or check real user registration.

## Features

- Streamlit interface for fictional record selection.
- Input normalization, deduplication and synthetic results.
- Concurrent processing with `ThreadPoolExecutor`.
- Pandas table and CSV export.
- Automated unit tests and GitHub Actions CI.
- Optional local Selenium exercise.

## Run the demo locally (Windows PowerShell)

Install Python 3.11, then run from the repository folder:

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

Use the local URL shown in the terminal (usually http://localhost:8501), select fictional records and click **Process samples**.

**Entry point: `app.py`.** Running `selenium_demo.py` is *not* necessary; it is a supplementary local browser exercise, not the author's research project.

## Test

```powershell
python -m unittest discover -s tests -v
```

The GitHub Actions workflow in `.github/workflows/ci.yml` runs syntax checks and portfolio unit tests on pushes and pull requests. It does **not** perform live account checks, browser integration tests, or deployments.

## Architecture

```mermaid
flowchart TD
    A[Fictional fixtures] --> B[Streamlit selections]
    B --> C[Normalization and deduplication]
    C --> D[Concurrent synthetic processing]
    D --> E[Pandas DataFrame]
    E --> F[UI display and CSV export]
```

## Files

| File | Description |
| --- | --- |
| `app.py` | Main demo Streamlit application |
| `core.py` | Synthetic processing logic |
| `selenium_demo.py` | Optional local browser exercise |
| `demo/local_page.html` | Local test page |
| `tests/test_core.py` | Portfolio unit tests |
| `.github/workflows/ci.yml` | CI configuration |
| `requirements.txt` | Dependencies |

## Research and contributions

The original research explored Selenium automation, Streamlit, Pandas, and email input validation; the author extended it with **`concurrent.futures` multithreading**. The work was presented at the **International Conference on Emerging Research in Computational Science (2025)**.

Contributions to this demo are welcome: improve the UI and accessibility, add fictional platform adapters, extend local testing, benchmark concurrency and improve documentation. Use only controlled fixtures or authorized systems; respect CAPTCHA and account-owner notification mechanisms.

See the [research-oriented `main` branch](../../tree/main) for the academic context.

**Author:** Muzammil S · B.Tech Artificial Intelligence & Data Science · [GitHub](https://github.com/MuzammilSheikahamed) · [LinkedIn](https://www.linkedin.com/in/muzammil-ai-ds/)