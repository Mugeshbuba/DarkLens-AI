# DarkLens AI

### A Journey-Aware Automated Framework for Detecting Deceptive Design Patterns in E-Commerce Platforms

## Project Overview

DarkLens AI is a research-based web application that automatically analyses e-commerce websites to identify potentially deceptive design patterns (dark patterns).

The system uses Playwright browser automation to simulate a predefined shopping journey, capture screenshots, collect evidence, and analyse website behaviour.

It focuses on four dark patterns:

1. **Drip Pricing** – Additional charges revealed during later stages of shopping.
2. **Basket Sneaking** – Unwanted products or services added to the shopping cart without explicit user selection.
3. **False Urgency** – Misleading countdown timers or limited-stock messages.
4. **Confirm Shaming** – Guilt-inducing messages that manipulate users into accepting an option.

## Main Modules

1. Website Input
2. Automated Browser Navigation
3. Screenshot and Evidence Collection
4. Dark Pattern Detection
5. Journey Evidence Correlation
6. Audit Report Generation

## Technology Stack

| Component | Technology |
|---|---|
| Frontend | React, HTML, CSS, JavaScript |
| Backend | Python, FastAPI |
| Browser Automation | Playwright |
| Machine Learning | Scikit-learn |
| Text Processing | TF-IDF |
| ML Algorithm | Logistic Regression |
| Database | SQLite |
| Development Tools | VS Code, Git |

## Research Contribution

DarkLens AI explores journey-aware evidence correlation by analysing information collected across multiple stages of an e-commerce shopping journey rather than relying only on individual screenshots.

The research will evaluate whether combining evidence from multiple stages improves dark pattern detection and reduces false positives.

## Project Scope

- Analyse predefined shopping journeys.
- Capture screenshots at important stages.
- Collect and correlate evidence.
- Detect four targeted dark patterns.
- Generate evidence-based audit reports.
- Stop before actual purchases or payments.

## Project Structure

```text
DarkLens-AI/
├── backend/
├── frontend/
├── research/
├── documentation/
├── screenshots/
├── .gitignore
└── README.md
```

## Project Status

Initial project setup and environment preparation.