# Selenium for Web Scraping in Criminal Investigations

**Academic research project (2025) — Muzammil S**

## About the research

**Leveraging Selenium for Web Scraping in Criminal Investigations** explored browser automation, email input validation, concurrent task execution, and structured presentation of results in an investigative research context.

This `main` branch contains my [original `Email_Check.py` academic prototype](./Email_Check.py). It explores real-world browser workflows as research, but external service interfaces, behavior, and compatibility may have changed since the project was developed. The code is an experimental prototype, not a validated or production-ready investigative tool. The separate, AI-assisted [portfolio `demo` branch](../../tree/demo) uses fictional records and local fixtures; it is not the original research implementation.

## My contributions

- Created a Python and Streamlit interface to collect multiline inputs and display grouped results.
- Used Selenium WebDriver and WebDriver Manager for browser automation.
- Implemented input validation and error/timeout handling.
- Extended the prototype with **multithreading via `concurrent.futures.ThreadPoolExecutor`** using up to five workers.
- Used `as_completed` for collecting completed concurrent tasks.
- Represented grouped results with **Pandas**.

No quantified speedup or verified accuracy is claimed without a reproducible benchmark.

## Research architecture

```mermaid
flowchart TD
    A[Input collection] --> B[Input validation]
    B --> C[ThreadPoolExecutor tasks]
    C --> D[Browser automation research]
    D --> E[Aggregate outcomes]
    E --> F[Streamlit interface]
    E --> G[Pandas DataFrame]
```

## Technical stack

| Technology | Role |
| --- | --- |
| Python | Application logic |
| Selenium | Browser automation research |
| Streamlit | Interactive interface |
| concurrent.futures | Concurrent task scheduling and result collection |
| Pandas | Structured tabular results |
| WebDriver Manager | ChromeDriver management |

## Limitations and open research questions

- **CAPTCHA and anti-automation mechanisms:** Services can challenge or block browser automation. Research should respect those controls and test solutions only in controlled or authorized settings.
- **Account-owner alerts:** Recovery or authentication interactions can send notifications to account owners and may compromise privacy or investigative integrity. Use explicit authorization and controlled test accounts.
- **Unreliable inferences:** Timeouts, interface changes, and missing messages cannot prove account registration.
- **Coverage:** The prototype supports a limited number of interfaces; extending research is best done with local mock services or approved APIs.
- **Interface quality:** Progress indicators, accessibility, error reporting, and results exploration can be improved.
- **Concurrency:** Real performance and reliability require careful benchmarks, resource limits, and reproducible workloads.

## Future work and contributions

I welcome issues, suggestions and pull requests to improve the **public, controlled demonstration**. Useful directions include UI redesign, synthetic website fixtures, additional local Selenium tests, accessible error states, synthetic concurrency benchmarks, unit tests and reproducible experiments.

Contributions should not bypass CAPTCHA, conceal account-owner alerts or enumerate real user registrations without authorization.

## Original research implementation

The original Streamlit application entry point is **[`Email_Check.py`](./Email_Check.py)**, not `selenium_demo.py`. Its dependencies are listed in `requirements.txt`. It was developed as an academic research prototype and **has not been verified to work with present-day third-party services**.

For local setup on Windows using Python 3.11:

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

In an explicitly authorized research or testing environment, its Streamlit entry point is:

```powershell
python -m streamlit run Email_Check.py
```

**Important:** Only test with identities and systems you control or are specifically authorized to assess. The prototype interacts with account-related forms that may trigger notifications or security challenges. Do not use it to enumerate real people's accounts or circumvent website protections. Results should not be treated as evidence of account registration without independent validation. The older `validate-email-address` dependency may require maintenance or replacement for newer Python environments.

## Run the separate public-safe demonstration

Select the [`demo` branch](../../tree/demo) for the runnable fictional-data `app.py`, its test fixtures, and the portfolio CI workflow. `selenium_demo.py` is an optional local exercise from the portfolio adaptation, **not the original research project**.

## Academic presentation

The research was presented as **Leveraging Selenium for Web Scraping in Criminal Investigation** at the **International Conference on Emerging Research in Computational Science (2025)**.

Research paper citation, DOI and links can be added when bibliographic details and sharing permissions are verified.

## Author

**Muzammil S**  
B.Tech — Artificial Intelligence & Data Science  
Dr. Mahalingam College of Engineering and Technology

[GitHub](https://github.com/MuzammilSheikahamed) · [LinkedIn](https://www.linkedin.com/in/muzammil-ai-ds/)

## Licensing

A public repository and invitation to contribute do not automatically grant a reuse license. Confirm institutional, coauthor and publisher rights before choosing a license or adding the research paper.