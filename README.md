# FreelanceOS

FreelanceOS is an agentic operating system designed to automate, streamline, and manage the freelance lifecycle. It coordinates multiple specialized AI agents (using an orchestrator pattern) to manage client relations, project proposals, task execution, invoicing, and personal development.

## Project Structure

```text
FreelanceOS/
│
├── backend/                  # Python/FastAPI Backend
│   ├── agents/               # AI agents logic (Orchestrator, specialized agents)
│   ├── tools/                # Agent tools (email, invoice generation, search, etc.)
│   ├── memory/               # Context preservation and agent memory systems
│   ├── database/             # Relational and vector database adapters
│   ├── models/               # Pydantic schemas and database models
│   ├── config/               # Application configuration and settings
│   ├── main.py               # FastAPI entrypoint
│   └── requirements.txt      # Python dependencies
│
├── frontend/                 # Web interface (React/Next.js/HTML)
│
├── docs/                     # Documentation and architecture diagrams
│   └── architecture.md
│
├── .env                      # Local environment configuration
├── .gitignore
└── README.md
```

## Getting Started

### Prerequisites
- Python 3.10+
- Node.js (for the frontend, when configured)

### Installation
1. Clone the repository (or copy it locally).
2. Set up the Python virtual environment:
   ```bash
   cd backend
   python -m venv .venv
   # On Windows:
   .venv\Scripts\activate
   # On macOS/Linux:
   source .venv/bin/activate
   pip install -r requirements.txt
   ```
3. Configure the environment:
   Copy `.env` and fill in your details/API keys.
4. Run the backend server:
   ```bash
   python main.py
   ```

## License
MIT License
