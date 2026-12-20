# ADEA — Autonomous Data Engineering Agent

An LLM-powered autonomous platform for monitoring, debugging, investigating, and assisting with the recovery of data pipelines.

## 1. Overview

ADEA (Autonomous Data Engineering Agent) aims to simplify data pipeline monitoring and troubleshooting using Data Engineering, Retrieval-Augmented Generation (RAG), and Agentic AI.

The platform will investigate pipeline failures, analyze logs, identify potential root causes, retrieve relevant technical knowledge, and recommend recovery actions with human approval.

## 2. Problem Statement

Modern data pipelines can fail because of:

- Schema mismatches
- Missing or duplicate records
- Invalid data types
- Data quality issues
- Database connection failures
- ETL processing errors

Investigating these failures manually can be time-consuming.

ADEA aims to automate parts of this investigation and assist engineers in resolving pipeline incidents.

## 3. Project Objectives

- Build reliable data ingestion pipelines.
- Implement automated data quality validation.
- Monitor pipeline executions and failures.
- Use RAG to retrieve relevant technical documentation.
- Develop AI agents for pipeline investigation and troubleshooting.
- Generate understandable root-cause analysis reports.
- Recommend recovery actions with human approval.

## 4. Technology Stack

| Component | Technology |
|---|---|
| Programming Language | Python |
| Database | PostgreSQL |
| Data Processing | Apache Spark / PySpark |
| Data Storage | Parquet / Delta Lake |
| Workflow Orchestration | Apache Airflow |
| LLM | Google Gemini / Ollama |
| RAG Framework | LangChain |
| Agent Framework | LangGraph |
| Vector Database | Qdrant |
| API | FastAPI |
| Frontend | React |
| Containerization | Docker |
| Version Control | Git and GitHub |

## 5. Architecture

The planned architecture consists of:

1. Data Sources
2. Data Ingestion
3. Data Processing and Validation
4. Pipeline Monitoring
5. Failure Investigation
6. RAG Knowledge Retrieval
7. AI Agent Orchestration
8. Human Approval
9. Controlled Pipeline Recovery
10. Incident Reporting

*The architecture will be updated as implementation progresses.*

## 6. Project Structure

```text
Autonomous-Data-Engineering-Agent/
│
├── airflow/
├── config/
├── data/
│   ├── processed/
│   ├── raw/
│   └── sample/
│
├── databricks/
├── docs/
├── evaluation/
├── frontend/
├── logs/
│
├── src/
│   └── adea/
│       ├── core/
│       ├── database/
│       ├── ingestion/
│       └── validation/
│
├── tests/
│   ├── integration/
│   └── unit/
│
├── .env.example
├── .gitignore
├── README.md
└── requirements.txt
```

## 7. Current Development Status

### Completed

- Initial Python project structure.
- Python virtual environment setup.
- Environment configuration using python-dotenv.
- CSV ingestion using Pandas.
- Basic data quality validation.
- PostgreSQL database setup.
- Python PostgreSQL connection implementation.
- Initial Git repository and GitHub integration.

### Planned

- PostgreSQL schema design and SQL operations.
- Advanced data quality checks.
- PySpark-based ETL pipelines.
- Parquet and Delta Lake integration.
- Apache Airflow orchestration.
- Pipeline monitoring and failure detection.
- RAG knowledge base using Qdrant.
- Agentic workflows using LangGraph.
- FastAPI backend and React frontend.
- Docker-based deployment and testing.

## 8. Installation and Setup

### Prerequisites

- Python 3.13
- PostgreSQL
- Git
- Visual Studio Code

### Clone the repository

```bash
git clone https://github.com/sohamdinda/Autonomous-Data-Engineering-Agent.git
cd Autonomous-Data-Engineering-Agent
```

### Create virtual environment

```bash
py -3.13 -m venv .venv
```

### Activate virtual environment (Windows PowerShell)

```powershell
.venv\Scripts\activate
```

### Install dependencies

```bash
python -m pip install -r requirements.txt
```

### Configure environment variables

Copy `.env.example` to `.env` and configure the required database credentials and API keys.

Never commit `.env` or expose passwords and API keys.

## 9. Project Vision

ADEA aims to demonstrate how traditional Data Engineering workflows can be enhanced with AI-driven investigation, intelligent troubleshooting, and controlled recovery.

The primary focus is building a reliable Data Engineering platform, with GenAI and Agentic AI providing intelligent assistance.

---

**Project:** ADEA — Autonomous Data Engineering Agent  
**Status:** Under Development  
**Author:** Soham Dinda