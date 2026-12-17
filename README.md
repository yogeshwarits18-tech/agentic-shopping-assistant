# Agentic Shopping Assistant

An AI-assisted shopping application built using **Python, FastAPI, Streamlit, and SQLite**. It helps users search products, compare specifications, check inventory, and retrieve product information through a conversational interface.

## Features

- **Product Search:** Search the product catalogue using keywords and category filters.
- **Product Comparison:** Compare multiple products based on their available details.
- **Inventory Management:** Check product stock availability.
- **Product Knowledge Retrieval:** Retrieve relevant product descriptions and specifications using lexical matching.
- **Agent Orchestration:** Route user requests to appropriate tools based on the detected intent.
- **REST API:** Expose application functionality through FastAPI endpoints.
- **Interactive Chat Interface:** Communicate with the assistant through a Streamlit application.
- **Automated Testing:** Validate core business logic using Pytest.
- **Optional LLM Integration:** Support OpenAI function/tool calling when an API key is configured.

## Technologies Used

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Backend Framework | FastAPI |
| Frontend Framework | Streamlit |
| Database | SQLite |
| API Architecture | REST APIs |
| AI Integration | OpenAI Function/Tool Calling (Optional) |
| Testing | Pytest |
| Development Tools | Visual Studio Code, Git, GitHub |

## System Architecture

```text
                 User
                   |
                   v
             Streamlit UI
                   |
                   v
             FastAPI Backend
                   |
                   v
          Agent / Request Router
                   |
          +--------+--------+
          |        |        |
          v        v        v
       Search   Compare  Inventory
          |        |        |
          +--------+--------+
                   |
                   v
             SQLite Database
                   |
                   v
             Tool Results
                   |
                   v
            Assistant Response
```

The product knowledge retrieval tool is also available to retrieve relevant catalogue information.

**Note:** The default local mode uses deterministic request-routing logic. When configured with an OpenAI API key, the application can use LLM-based function/tool calling.

## Project Structure

```text
agentic_shopping_assistant/
│
├── app/
│   ├── __init__.py
│   ├── database.py
│   ├── tools.py
│   ├── agent.py
│   └── main.py
│
├── tests/
│   └── test_tools.py
│
├── streamlit_app.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

### Module Description

| File | Responsibility |
|---|---|
| `database.py` | Initializes the SQLite database and product catalogue. |
| `tools.py` | Implements product search, comparison, inventory checking, and knowledge retrieval. |
| `agent.py` | Handles request routing and optional LLM-based tool calling. |
| `main.py` | Defines FastAPI application and REST API endpoints. |
| `streamlit_app.py` | Provides the interactive chat interface. |
| `test_tools.py` | Contains automated tests for core tool functionality. |

## Installation and Setup

### 1. Prerequisites

- Python 3.10 or newer
- Visual Studio Code (recommended)
- Git

Verify Python installation:

```bash
python --version
```

### 2. Clone the Repository

```bash
git clone https://github.com/yogeshwarits18-tech/agentic-shopping-assistant.git
```

Navigate into the project directory:

```bash
cd agentic-shopping-assistant
```

### 3. Create a Virtual Environment

For Windows PowerShell:

```powershell
py -m venv .venv
```

Activate the environment:

```powershell
.venv\Scripts\Activate.ps1
```

If PowerShell blocks activation, use Command Prompt:

```cmd
.venv\Scripts\activate.bat
```

### 4. Install Dependencies

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

## Running the Application

### 1. Start the Backend

Run the following command from the project root:

```bash
uvicorn app.main:app --reload
```

The FastAPI backend will be available at:

http://127.0.0.1:8000

Explore and test the API using Swagger UI:

http://127.0.0.1:8000/docs

Keep this terminal running.

### 2. Start the Frontend

Open a second terminal in the project directory.

Activate the virtual environment again:

```powershell
.venv\Scripts\Activate.ps1
```

Start the Streamlit application:

```bash
streamlit run streamlit_app.py
```

The user interface will usually be available at:

http://localhost:8501

## Sample User Queries

Try the following queries in the shopping assistant:

- Find a laptop under 60000 for programming.
- Compare three laptops under 60000.
- Is AsterBook Pro 14 in stock?
- Which product has 16GB RAM?
- Find headphones and check availability.

The assistant routes supported requests to the corresponding product tools and returns the results.

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Returns the welcome message. |
| GET | `/health` | Checks application health. |
| POST | `/chat` | Processes a natural-language shopping request. |
| POST | `/products/search` | Searches the product catalogue. |
| GET | `/products/{product_id}/inventory` | Checks product inventory. |
| POST | `/products/compare` | Compares selected products. |
| GET | `/knowledge?question=...` | Retrieves relevant product information. |

## Agent Workflow

The application follows a tool-based request-handling workflow:

1. The user submits a shopping query through the Streamlit interface.
2. The request is sent to the FastAPI backend.
3. The agent/request router identifies the user's intent.
4. The appropriate Python tool is selected.
5. The selected tool interacts with the SQLite database.
6. The tool returns the requested product information.
7. The assistant presents the result to the user.

**Workflow:**

```text
User Query
    |
    v
Agent / Request Router
    |
    v
Tool Selection
    |
    v
Python Business Tool
    |
    v
SQLite Database
    |
    v
Tool Result
    |
    v
Assistant Response
```

## Optional OpenAI Tool Calling

The application includes an optional OpenAI integration for LLM-based tool selection.

To enable it:

1. Create a `.env` file using `.env.example` as a template.
2. Add your API key to the `OPENAI_API_KEY` variable.
3. Configure `OPENAI_MODEL` with a model available to your API account.
4. Install `python-dotenv` if using a `.env` file:

```bash
pip install python-dotenv
```

5. Configure environment-variable loading in the application or set the variables directly in your terminal.

Example for Windows PowerShell:

```powershell
$env:OPENAI_API_KEY="your_api_key"
$env:OPENAI_MODEL="gpt-4o-mini"
uvicorn app.main:app --reload
```

**Security:** Never upload your `.env` file or expose API keys in public repositories. API usage may incur charges.

The application can also run in its local demo mode without an API key.

## Testing

Run the automated tests from the project root:

```bash
python -m pytest -q
```

The tests cover core functionality such as:

- Product search and budget filtering.
- Inventory availability checks.
- Handling known and unknown products.
- Product knowledge retrieval.

The current implementation has four passing test cases.

## Current Limitations

- The default local mode uses deterministic request routing rather than autonomous LLM reasoning.
- Product knowledge retrieval uses basic lexical matching rather than vector embeddings.
- No persistent conversational memory is implemented.
- The application does not process real orders or payments.
- The product catalogue uses sample data stored in SQLite.
- The application is a local prototype and is not deployed as a production service.

## Future Enhancements

- Integrate embedding-based semantic search and a vector database.
- Implement retrieval-augmented generation (RAG).
- Add persistent conversational memory.
- Improve intent recognition and multi-step tool orchestration.
- Add user authentication and order management.
- Introduce comprehensive integration and edge-case testing.
- Deploy the application to a cloud platform.

## Author

**YOGESHWARI TS**

GitHub: https://github.com/yogeshwarits18-tech

---

If you find this project useful, feel free to explore the repository and its implementation.
