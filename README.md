# Retail Insights Assistant --- GenAI Powered Analytics System

**Author:** Pedda Manikanta Kantheti

------------------------------------------------------------------------

## Overview

The Retail Insights Assistant is a multi-agent, LLM-powered analytics
solution designed to help retail teams interact with large sales
datasets using natural language.

Instead of manually writing SQL queries or building dashboards, users
can simply ask business questions such as:

-   "Which region generated the highest revenue?"\
-   "What are the top-performing product categories?"\
-   "Summarize overall sales performance."

The assistant translates these queries into SQL, retrieves relevant data
from a structured database, validates the results, and produces concise
business insights --- all within an interactive Streamlit interface.

This project demonstrates how Generative AI can be integrated with
structured data systems to enable faster, more intuitive
decision-making.

------------------------------------------------------------------------

## System Overview

The solution follows a modular multi-agent architecture to ensure
reliability, scalability, and clear separation of responsibilities.

### Core Workflow:

1.  User submits a natural language query.\
2.  SQL Agent converts the query into an executable SQL statement.\
3.  Execution Agent retrieves data from SQLite.\
4.  Validation Agent checks query correctness and output consistency.\
5.  Insight Agent generates an executive-ready summary.\
6.  Results are displayed through a Streamlit UI.

This layered design helps reduce hallucinations while improving
analytical accuracy.

------------------------------------------------------------------------

## Key Features

-   Multi-agent orchestration for structured reasoning\
-   Natural language to SQL translation\
-   Automated insight generation\
-   Built-in validation layer\
-   Interactive Streamlit interface\
-   Modular and extensible architecture\
-   Designed with scalability in mind

------------------------------------------------------------------------

## Tech Stack

**Language:** Python\
**LLM:** OpenAI (GPT-4o-mini recommended for efficiency)\
**Database:** SQLite\
**Frontend:** Streamlit\
**Data Processing:** Pandas

------------------------------------------------------------------------

## Setup and Execution Guide

### 1. Clone the Repository

``` bash
git clone <your-repo-link>
cd Retail-Insights-Assistant
```

------------------------------------------------------------------------

### 2. Create Virtual Environment

``` bash
python -m venv .venv
source .venv/bin/activate
```


------------------------------------------------------------------------

### 3. Install Dependencies

``` bash
pip install -r requirements.txt
```

------------------------------------------------------------------------

### 4. Configure API Key

Create a `.env` file in the project root:

    OPENAI_API_KEY=api key

Ensure the key is valid and has available quota.

------------------------------------------------------------------------

### 5. Add Sales Data

Place your CSV sales files inside the designated data directory.

The ingestion pipeline will automatically:

-   Clean column names\
-   Normalize schema\
-   Load data into SQLite

------------------------------------------------------------------------

### 6. Run the Application

``` bash
streamlit run app/main.py
```

Once launched, open the provided localhost URL in your browser.

You can now begin querying your dataset conversationally.

------------------------------------------------------------------------

## Assumptions

-   Sales data is structured and suitable for relational querying.\
-   Column normalization occurs during ingestion to prevent schema
    mismatches.\
-   Queries are primarily analytical rather than transactional.\
-   The LLM has access to schema context for accurate SQL generation.

------------------------------------------------------------------------

## Limitations

While the assistant performs well for analytical workloads, a few
constraints remain:

-   SQLite is used for local execution and is not intended for very
    large datasets.\
-   Extremely complex joins or deeply nested queries may require
    optimization.\
-   The system currently operates on batch-ingested data rather than
    real-time streams.\
-   LLM responses depend on prompt quality and schema clarity.

These limitations were considered acceptable for the scope of this
implementation.

------------------------------------------------------------------------

## Scalability Considerations

Although the prototype uses SQLite, the architecture is designed to
scale.

For datasets exceeding 100GB, the following enhancements are
recommended:

-   Store raw data in a cloud data lake (AWS S3, Google Cloud Storage).\
-   Process data using distributed engines such as Apache Spark or
    Databricks.\
-   Move curated datasets into a cloud warehouse like Snowflake or
    BigQuery.\
-   Implement Retrieval-Augmented Generation (RAG) to limit context
    size.\
-   Introduce query caching to reduce repeated LLM calls.

This approach enables high-throughput analytics while maintaining low
latency.

------------------------------------------------------------------------

## Possible Improvements / Future Enhancements

Several extensions could further strengthen the system:

-   Vector database integration for semantic retrieval\
-   Real-time streaming ingestion\
-   Advanced visualization dashboards\
-   Role-based access control\
-   Predictive analytics using ML models\
-   Automated data quality checks\
-   LLM fallback strategy for improved reliability

These enhancements would move the assistant closer to production
readiness.

------------------------------------------------------------------------

## Project Highlights

This project showcases the practical integration of Generative AI with
structured analytics systems.

It demonstrates:

-   Agent-based orchestration\
-   Prompt-driven SQL generation\
-   Insight automation\
-   Scalable architectural thinking

The Retail Insights Assistant represents a step toward conversational
business intelligence --- where complex analytics can be accessed as
easily as asking a question.

------------------------------------------------------------------------

## Final Note

This implementation focuses on balancing usability, modularity, and
scalability while keeping the system lightweight enough for rapid
deployment.

The design choices reflect real-world data engineering patterns and
emphasize clarity, maintainability, and extensibility.

------------------------------------------------------------------------
