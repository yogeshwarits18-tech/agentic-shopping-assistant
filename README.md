# Agentic Shopping Assistant

A beginner-friendly Python project for a Wipro Developer L1 / AI Native Agentic Commerce portfolio.

## What it demonstrates
- Python business logic split into reusable modules
- SQLite product catalogue and inventory
- FastAPI REST endpoints
- Agent orchestration with tools: product search, comparison, inventory check and product-knowledge retrieval
- Optional OpenAI function/tool calling (when an API key is configured)
- Local demo mode without an API key
- Streamlit chat interface
- Pytest unit tests

**Honest scope:** Without `OPENAI_API_KEY`, the app uses a deterministic local routing demo. With a key, it uses an LLM to decide which tools to call. The knowledge retrieval is a simple lexical retrieval baseline, not a production vector database. No real orders or payments are processed.

## 1. Requirements
- Python 3.10 or newer
- VS Code recommended
- Internet only for installing packages and optional LLM API calls

Check Python:
```bash
python --version
```

## 2. Open the project
Extract the ZIP, then open the `agentic_shopping_assistant` folder in VS Code.

## 3. Create and activate a virtual environment

Windows PowerShell:
```powershell
py -m venv .venv
.venv\\Scripts\\Activate.ps1
```

If PowerShell blocks activation, use Command Prompt:
```cmd
.venv\\Scripts\\activate.bat
```

## 4. Install dependencies
```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

## 5. Start the backend
In the VS Code terminal:
```bash
uvicorn app.main:app --reload
```
Open http://127.0.0.1:8000/docs to try the API.
Keep this terminal running.

## 6. Start the user interface
Open a **second terminal** in the same project folder, activate `.venv` again, then run:
```bash
streamlit run streamlit_app.py
```
Streamlit will show a local browser URL, usually http://localhost:8501.

## 7. Try these prompts
- Find a laptop under 60000 for programming.
- Compare three laptops under 60000.
- Is AsterBook Pro 14 in stock?
- Which product has 16GB RAM?
- Find headphones and check availability.

For the best demo, try the first prompt and show the tools-used line.

## 8. Enable LLM tool calling (optional)
1. Create a `.env` file by copying `.env.example`.
2. Put your own API key in `OPENAI_API_KEY`.
3. Set `OPENAI_MODEL` to a model available to your API account.
4. Install `python-dotenv` (`pip install python-dotenv`) and add `from dotenv import load_dotenv; load_dotenv()` at the top of `app/agent.py`, OR set the environment variables in your terminal before starting Uvicorn.

PowerShell example for the current terminal:
```powershell
$env:OPENAI_API_KEY="your_key_here"
$env:OPENAI_MODEL="gpt-4o-mini"
uvicorn app.main:app --reload
```
Never commit `.env` or expose your API key in GitHub, screenshots or interviews. API usage may incur charges. You can complete the local demo without a key.

## 9. Run tests
Stop neither server if you want the UI open; run tests in another terminal:
```bash
pytest -q
```

## 10. Project structure
```text
agentic_shopping_assistant/
  app/
    __init__.py
    database.py
    tools.py
    agent.py
    main.py
  tests/
    test_tools.py
  streamlit_app.py
  requirements.txt
  .env.example
  .gitignore
  README.md
```

## 11. API endpoints
- `GET /` - welcome message
- `GET /health` - health check
- `POST /chat` - send a natural-language shopping request
- `POST /products/search` - search products
- `GET /products/{product_id}/inventory` - check stock
- `POST /products/compare` - compare product IDs
- `GET /knowledge?question=...` - retrieve product information

## 12. How to explain it in an interview
**Problem:** Customers need to search, compare and understand products using natural language.

**Solution:** I built a shopping assistant with a Python backend. It routes a request to catalogue tools for searching, comparison, inventory and product knowledge. When an LLM API key is configured, the model selects tools using function calling. Otherwise, a local demo router makes the project runnable without external credentials.

**Agent workflow:** User request -> agent -> tool selection -> Python tool -> SQLite -> tool result -> final answer.

**RAG explanation:** The knowledge endpoint retrieves relevant catalogue descriptions and specifications, then the assistant can use the retrieved facts to answer. Current retrieval is lexical matching; it is a baseline and not a vector-embedding implementation.

**Testing:** Pytest checks budget filtering, known/unknown inventory and knowledge retrieval.

## 13. Important before adding to your resume
Run the project yourself, understand each file, test the endpoints and make at least one meaningful improvement. Do not claim vector databases, production deployment, payment integration or autonomous purchasing: they are not implemented here.
