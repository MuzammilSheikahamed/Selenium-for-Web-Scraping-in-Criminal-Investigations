# Selenium for Web Scraping in Criminal Investigations

**Academic research project (2025) — Muzammil S**

## About the research

**Leveraging Selenium for Web Scraping in Criminal Investigations** explored browser automation, email input validation, concurrent task execution, and structured presentation of results in an investigative research context.

This repository documents the academic work and its engineering contributions. The original `Email_Check.py` prototype is retained separately, because its live integrations interact with third-party authentication and recovery services. The working public portfolio adaptation can be found on the [`demo` branch](../../tree/demo). The portfolio application is not the original research code.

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

## Run the public demonstration

Select the [`demo` branch](../../tree/demo) to find the runnable `app.py`, dependencies and the precise setup instructions. `selenium_demo.py` is an optional local exercise, not my original research project.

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