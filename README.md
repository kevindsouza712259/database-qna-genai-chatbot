# Database QnA - GenAI Capstone

A GenAI-powered chatbot that answers travel spend questions using natural language by combining SQLite, SQL, Large Language Models (LLMs), and the Tiger AI Gateway.

---

## Project Overview

This project was developed as part of the **Database QnA – GenAI Capstone**.

The chatbot enables business users to ask travel spend questions in plain English. It identifies the user's intent, executes the appropriate SQL query on a SQLite database, and uses an LLM to generate business-friendly insights.

Example:

**User**

> What is the total spend?

**Bot**

> The total travel spend for Invoice Year 2025 is $7,726,595.01. This represents the aggregate expenditure across all travel categories.

---

## Problem Statement

Travel spend data is stored inside a SQL database.

Business users should be able to ask questions such as:

- What is the total spend?
- What is hotel spend?
- What is flight spend?
- What is the flight savings opportunity?
- What is the hotel savings opportunity?
- What is the total savings opportunity?
- What is the savings percentage?

Instead of writing SQL queries manually.

---

## Business Rules

The chatbot always answers using **InvoiceYear = 2025**.

### Savings Opportunity

Late bookings increase travel costs.

A booking is considered **late** when:

```
TravelAdvanceBookingDayCount < 15
```

Savings Opportunity is calculated as:

```
15% × TravelSpendAmount
```

Applicable only for:

- Flight
- Hotel

---

## KPI Definitions

| KPI | Description |
|------|-------------|
| Total Spend | Total travel expenditure |
| Hotel Spend | Total hotel expenditure |
| Flight Spend | Total flight expenditure |
| Flight Savings Opportunity | Potential savings from early flight bookings |
| Hotel Savings Opportunity | Potential savings from early hotel bookings |
| Total Savings Opportunity | Flight + Hotel Savings Opportunity |
| Savings Percentage | Total Savings Opportunity / Total Spend |

---

## Technology Stack

- Python 3
- SQLite
- Pandas
- Requests
- python-dotenv
- Tiger AI Gateway
- GPT-4o

---

## Project Structure

```text
Database_QnA_GenAI
│
├── data/
│   └── Data_Chatbot.csv
│
├── database/
│   ├── create_database.py
│   └── travel.db
│
├── src/
│   ├── app.py
│   ├── chatbot_service.py
│   ├── config.py
│   ├── database_manager.py
│   ├── intent_router.py
│   ├── llm_service.py
│   ├── prompt_builder.py
│   ├── sql_executor.py
│   ├── sql_queries.py
│   ├── total_spend.py
│   ├── hotel_spend.py
│   ├── flight_spend.py
│   ├── flight_savings.py
│   ├── hotel_savings.py
│   ├── total_savings.py
│   └── savings_percentage.py
│
├── tests/
│
├── requirements.txt
├── README.md
└── .env
```

---

## Solution Architecture

```
                    User
                      │
                      ▼
                 app.py (CLI)
                      │
                      ▼
              ChatbotService
                      │
        ┌─────────────┴─────────────┐
        ▼                           ▼
 IntentRouter                 SQLExecutor
                                      │
                                      ▼
                               SQLite Database
                                      │
                                      ▼
                              PromptBuilder
                                      │
                                      ▼
                                LLMService
                                      │
                                      ▼
                           Tiger AI Gateway
                                      │
                                      ▼
                          Natural Language Response
```

---

## Installation

### Clone the repository

```bash
git clone <repository-url>
cd Database_QnA_GenAI
```

---

### Create Virtual Environment

```bash
python3 -m venv chatbot
```

Activate

Linux / WSL

```bash
source chatbot/bin/activate
```

Windows

```bash
chatbot\Scripts\activate
```

---

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

### Configure Environment Variables

Create a `.env` file.

```
TIGER_API_KEY=YOUR_API_KEY
TIGER_BASE_URL=YOUR_BASE_URL
TIGER_MODEL=gpt-4o
```

---

### Create SQLite Database

```bash
python3 database/create_database.py
```

---

### Run the Chatbot

```bash
python3 -m src.app
```

---

## Sample Questions

```
What is total spend?

What is hotel spend?

What is flight spend?

What is the flight savings opportunity?

What is the hotel savings opportunity?

What is total savings opportunity?

What is the savings percentage?
```

---

## Running Tests

Run individual tests.

```bash
python3 -m tests.test_config

python3 -m tests.test_connection

python3 -m tests.test_database

python3 -m tests.test_sql_executor

python3 -m tests.test_intent_router

python3 -m tests.test_prompt_builder

python3 -m tests.test_llm_service
```

---

## Future Enhancements

- Natural language SQL generation using LLM
- SQL safety validation
- Conversation memory
- Streamlit web interface
- Logging and monitoring
- RAG-based business knowledge
- Dashboard integration
- Multi-year analysis
- Unit testing with pytest

---

## Author
Kevin D'Souza
GenAI Capstone Project