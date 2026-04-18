# Autonomous NL2SQL & Analytics Engine

![Homepage](assets/homepage.png)

### Live Demo
https://chat2sql.streamlit.app/

## Overview

An intelligent analytics platform that converts natural language business questions into safe PostgreSQL queries, executes them on Supabase, and returns visual insights with business summaries.

Designed with modular architecture, SQL guardrails, self-correction workflows, and production-style deployment patterns.

---

## Key Features

- Multi-agent query orchestration
- Natural language to PostgreSQL conversion
- SQL validation using SQLGlot
- Self-healing retry workflows
- Plotly analytics visualizations
- Supabase PostgreSQL backend
- Streamlit interactive UI
- CSV export
- Query history
- Modular Python codebase

---

## Demo Screenshot

![Demo](assets/demo-query.png)

---

## Example Questions

- Top 10 customers by total revenue
- Revenue by category
- Monthly sales trend
- Delivered vs shipped orders count
- Top payment methods by order count
- Average revenue by customer segment

---

## Architecture

```text
User Question
   ↓
Router Agent
   ↓
SQL Generator Agent
   ↓
SQL Reviewer Agent
   ↓
SQL Guardrails
   ↓
Supabase PostgreSQL
   ↓
Charts + Business Insight
```

---

## Tech Stack

- Python
- Groq API
- Llama 3.3 70B Versatile
- Supabase PostgreSQL
- Streamlit
- SQLAlchemy
- SQLGlot
- Plotly
- Pandas

---

## Project Structure

```text
nl2sql/
│── app.py
│── requirements.txt
│── README.md
│── .env.example
│
├── assets/
│   ├── homepage.png
│   └── demo-query.png
│
└── src/
    ├── agents/
    ├── services/
    ├── config.py
    ├── db.py
    ├── schema.py
    └── ui.py
```

---

## Run Locally

```bash
git clone <repo-url>
cd nl2sql
pip install -r requirements.txt
streamlit run app.py
```

---

## Engineering Highlights

- Multi-agent query orchestration
- Safe SQL generation with validation guardrails
- Self-correction execution workflows
- Real-time analytics visualization
- Cloud-hosted PostgreSQL integration
- Modular Python application design

---

## Author

Surendra  
AI Engineer | Generative AI | LLM Applications | Data Engineering
