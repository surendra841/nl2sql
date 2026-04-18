# Autonomous NL2SQL & Analytics Engine

A recruiter-focused portfolio project that converts natural language business questions into safe PostgreSQL queries, executes them on Supabase, and returns tabular insights, charts, and plain-English business summaries.

## What this project demonstrates

- Multi-agent NL2SQL workflow
- SQL guardrails using SQLGlot
- Self-correction loop for failed SQL
- PostgreSQL analytics on Supabase
- Plotly-based BI visualizations
- Streamlit-based interactive UI
- Modular project structure

## Features

- Ask questions in plain English
- Route intent before SQL generation
- Generate PostgreSQL queries with Groq LLM
- Review SQL before execution
- Validate SQL using SQLGlot
- Retry failed SQL with self-correction agent
- Render charts automatically where relevant
- Generate business insight summaries
- Download query results as CSV
- View recent query history
- Inspect correction/debug trail

## Tech Stack

- Groq
- Llama 3.3 70B Versatile
- Supabase PostgreSQL
- Streamlit
- SQLAlchemy
- SQLGlot
- Plotly
- Pandas

## Project Structure

```text
nl2sql/
│── app.py
│── requirements.txt
│── .env.example
│── README.md
│── .gitignore
│
├── src/
│   ├── __init__.py
│   ├── config.py
│   ├── db.py
│   ├── schema.py
│   ├── ui.py
│   │
│   ├── agents/
│   │   ├── __init__.py
│   │   ├── router.py
│   │   ├── sql_generator.py
│   │   ├── sql_reviewer.py
│   │   ├── sql_fixer.py
│   │   └── insight_generator.py
│   │
│   ├── services/
│   │   ├── __init__.py
│   │   ├── llm_service.py
│   │   ├── sql_validator.py
│   │   ├── executor.py
│   │   └── chart_service.py
│   │
│   └── utils/
│       └── __init__.py
```

## Dataset

This project uses an e-commerce orders dataset loaded into Supabase and normalized into these tables:

- customers
- products
- orders

## Example Questions

- Top 10 customers by total revenue
- Monthly sales trend
- Revenue by category
- Delivered vs shipped orders count
- Top payment methods by order count
- Average revenue by customer segment

## Architecture Flow

1. User enters a business question.
2. Router agent identifies intent and chart preference.
3. SQL generator agent creates a PostgreSQL query.
4. SQL reviewer agent checks and improves the query.
5. SQL validator enforces SELECT-only safe execution.
6. Executor runs the query on Supabase.
7. Self-correction agent retries if the query fails.
8. Insight agent summarizes the result in business language.
9. Plotly renders the visualization.

## Setup

### 1. Clone the repo

```bash
git clone <your-repo-url>
cd nl2sql
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate on Windows:

```bash
venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment

Create a `.env` file using `.env.example`.

### 5. Run the app

```bash
streamlit run app.py
```

## Environment Variables

Create a `.env` file with values like these:

```env
DB_HOST=your-supabase-host
DB_PORT=5432
DB_NAME=postgres
DB_USER=postgres
DB_PASSWORD=your-password

GROQ_API_KEY=your-groq-api-key
GROQ_MODEL=llama-3.3-70b-versatile
```

## Notes

- This is a minified portfolio implementation of a broader NL2SQL + BI system design.
- The project focuses on safe SQL generation, explainable analytics flow, and recruiter-visible engineering quality.
- For portfolio honesty, this repository demonstrates the minified version of the system architecture, not the full production-scale implementation.
