# Selenium for Web Scraping in Criminal Investigations

**Academic Research Project | 2025**

![Python](https://img.shields.io/badge/Python-3.11-3776AB?logo=python&logoColor=white)
![Selenium](https://img.shields.io/badge/Selenium-Browser%20Automation-43B02A?logo=selenium&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-Web%20Interface-FF4B4B?logo=streamlit&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-Data%20Processing-150458?logo=pandas&logoColor=white)
![GitHub Actions](https://img.shields.io/badge/GitHub%20Actions-CI-2088FF?logo=githubactions&logoColor=white)

## Project overview

This repository contains a public portfolio demonstration inspired by the academic research project **Leveraging Selenium for Web Scraping in Criminal Investigations**. The original research explored how browser automation, input validation, concurrent processing and structured data representation could support investigative workflows and reduce manual effort.

This portfolio adaptation, prepared with AI assistance, uses fictional fixture records and a local HTML page to demonstrate the underlying engineering concepts. It does not contact third-party login or account recovery services, determine real account registration, or process personal email addresses. The original research code is not included in this public demonstration.

## Features

- Interactive Streamlit interface for selecting synthetic records.
- Input normalization and duplicate removal.
- Concurrent processing using Python's `ThreadPoolExecutor`.
- Structured Pandas DataFrames and CSV export.
- Optional Selenium browser automation exercise using a local HTML page.
- Automated unit tests using Python's `unittest` framework.
- Continuous integration using GitHub Actions.

## Technology stack

| Technology | Purpose |
| --- | --- |
| Python | Application logic and data processing |
| Selenium | Local browser automation exercise |
| Streamlit | Interactive web interface |
| Pandas | Tabular data representation and CSV export |
| concurrent.futures | Concurrent task execution |
| unittest | Automated unit testing |
| GitHub Actions | Continuous integration |
| HTML | Local browser testing fixture |

## System architecture

```mermaid
flowchart TD
    A[Fictional sample records] --> B[Streamlit input selection]
    B --> C[Normalize and deduplicate]
    C --> D[Concurrent synthetic data processing]
    D --> E[Pandas DataFrame]
    E --> F[Streamlit results table]
    E --> G[CSV download]
```

The optional Selenium exercise runs separately against a local HTML fixture to demonstrate browser interaction.

## Getting started

### Prerequisites

- Python 3.11 (recommended)
- Git, if cloning the repository
- Google Chrome, for the optional Selenium exercise

### 1. Clone the repository

```bash
git clone https://github.com/MuzammilSheikahamed/Selenium-for-Web-Scraping-in-Criminal-Investigations.git
cd Selenium-for-Web-Scraping-in-Criminal-Investigations
```

If you already have the project files, open the project folder directly instead.

### 2. Create and activate a virtual environment

Windows PowerShell:

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Windows Command Prompt:

```cmd
py -3.11 -m venv .venv
.venv\Scripts\activate.bat
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Run the Streamlit application

```bash
python -m streamlit run app.py
```

Open the local URL displayed in the terminal, usually `http://localhost:8501`.

Select the sample records and click **Process samples**. All results are fixed fictional fixtures.

## Optional Selenium exercise

With Google Chrome installed, run:

```bash
python selenium_demo.py
```

The exercise reads two labels from the included local HTML page. Selenium may need to download a compatible browser driver on first use.

## Automated testing

Run the unit tests locally:

```bash
python -m unittest discover -s tests -v
```

The five unit tests cover input normalization, duplicate removal, rejection of non-fixture records, empty input and result handling.

## Continuous integration (CI)

The GitHub Actions workflow is defined in `.github/workflows/ci.yml`. It runs on pushes and pull requests and can also be triggered manually.

```mermaid
flowchart LR
    A[Push or pull request] --> B[Check out code]
    B --> C[Set up Python 3.11]
    C --> D[Install dependencies]
    D --> E[Check Python syntax]
    E --> F[Run unit tests]
```

Workflow results can be viewed in the repository's **Actions** tab. This workflow performs continuous integration only; it does not deploy the application or run live browser checks.

## Repository structure

```text
.
├── app.py                    # Streamlit interface
├── core.py                   # Synthetic record processing
├── selenium_demo.py          # Local browser automation exercise
├── demo/
│   └── local_page.html       # Local HTML fixture
├── tests/
│   └── test_core.py          # Unit tests
├── .github/
│   └── workflows/
│       └── ci.yml            # CI workflow
├── requirements.txt          # Python dependencies
├── .gitignore                # Excluded local files
└── README.md                 # Project documentation
```

## Data engineering relevance

| Concept | Demonstration |
| --- | --- |
| Data ingestion | Selection of fictional input records |
| Data quality | Input validation, normalization and deduplication |
| Concurrent processing | Python ThreadPoolExecutor |
| Data transformation | Conversion of processed records into structured results |
| Data representation | Pandas DataFrames |
| Data export | CSV download |
| Quality assurance | Unit tests and CI automation |

## Limitations and responsible use

- This is a learning prototype, not a production investigation system or enterprise data pipeline.
- All processed records are fictional; no real account registration is verified.
- The application does not include a production database, cloud orchestration or automated deployment.
- The local Selenium exercise is separate from the synthetic data processing workflow.
- The original research prototype did not include this portfolio adaptation's new tests or CI workflow.

## Academic research

The original research was presented as **Leveraging Selenium for Web Scraping in Criminal Investigation** at the **International Conference on Emerging Research in Computational Science, 2025**.

## Author

**Muzammil S**  
B.Tech — Artificial Intelligence & Data Science (2021–2025)  
Dr. Mahalingam College of Engineering and Technology

[GitHub](https://github.com/MuzammilSheikahamed) · [LinkedIn](https://www.linkedin.com/in/muzammil-ai-ds/)
