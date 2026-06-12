# Student Data Retrieval Agent

An intelligent multi-agent system built using Google's Agent Development Kit (ADK) that automates student data retrieval, analysis, and reporting through natural language queries.

## Project Overview

This project leverages ADK to deploy autonomous agents capable of:
- Retrieving and querying student academic records
- Analyzing performance metrics and generating insights
- Handling natural language queries for data access
- Providing a clean frontend interface for interaction

## Project Structure
STUDENT_DATA_RETRIEVAL_AGENT/

|

├── agents/         <- ADK agent definitions & configurations

├── data/           <- Student datasets and data sources

├── frontend/       <- UI for interacting with the agent

├── output/         <- Generated reports and query results

├── tools/          <- Custom ADK tools for data retrieval

├── utils/          <- Helper functions and utilities

|

├── api.py          <- REST API endpoint definitions

├── main.py         <- Entry point

├── test.py         <- Unit tests

├── .env            <- Environment variables (not tracked)

└── pyproject.toml  <- Project dependencies

## Setup Instructions

### 1. Clone the Repository
```bash
git clone https://github.com/Daksh0508/student-data-retrieval-agent.git
cd student-data-retrieval-agent
```

### 2. Create Virtual Environment
```bash
python -m venv venv
source venv/bin/activate        # Linux / Mac
venv\Scripts\activate           # Windows
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Set Environment Variables
Create a `.env` file in the root directory:
GOOGLE_API_KEY=your_google_api_key_here

## Running the Project

### Run the Agent
```bash
python main.py
```

### Run the API
```bash
python api.py
```

### Run Tests
```bash
python test.py
```

## Tech Stack

| Layer | Technology |
|---|---|
| Agent Framework | Google ADK |
| Backend | Python, Flask |
| API | REST (api.py) |
| Frontend | HTML/CSS/JS |
| Database | MySQL |
| Environment | python-dotenv |

## Key Features

- Multi-Agent Architecture: specialized agents for retrieval, analysis, and response
- Natural Language Queries: ask questions in plain English
- Automated Reporting: generates structured output reports
- REST API: easily integrable with other systems
- Frontend Interface: clean UI for non-technical users

## Author

Daksh Bhardwaj
- GitHub: https://github.com/Daksh0508
- Email: dakshbhardwaj585@gmail.com
