# MES Assistant

MES Assistant is a local LLM assistant over a small manufacturing-execution-system (MES) dataset. It answers questions about machine incidents by calling tools that query the incident data, and answers questions about standard operating procedures (SOPs) with retrieval-augmented generation (RAG) over an SOP document. Everything runs on a local Ollama model: `qwen2.5:3b` for chat and tool calling, and `nomic-embed-text` for embeddings.

## Features

- **Open incidents tool** (`get_open_incidents`): lists incidents that are not resolved yet (status `open` or `in_progress`).
- **Incidents-by-machine tool** (`get_incidents_by_machine`): lists all incidents, of any status, for one machine code such as `CNC-02`.
- **SOP search** (`search_sop`): splits `sop.md` into sections, embeds them locally with `nomic-embed-text`, and returns the two sections closest to the question by cosine similarity.
- **`/chat` endpoint**: a `POST /chat` endpoint that takes `{"message": "..."}`, lets the model call the tools above, and returns the model's `reply` together with `tools_used`, the names of the tools it called.
- **Web page at `/`**: a small page with a question box and a Send button that calls `/chat` and shows the reply and the tools used.
- **Evaluation suite** (`run_evals.py`): sends the questions in `eval_cases.py` to `/chat` and checks the tool used and the words the reply must and must not contain.

## Requirements

- Python 3.13
- Ollama running locally, with these two models pulled:

```powershell
ollama pull qwen2.5:3b
ollama pull nomic-embed-text
```

## Run locally

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m uvicorn main:app
```

Then open http://127.0.0.1:8000/ in your browser.

## Run with Docker

This needs Docker Desktop. Ollama must already be running on the host machine, with the two models above pulled.

```powershell
docker build -t mes-assistant .
docker run --rm -p 8000:8000 -e OLLAMA_HOST=http://host.docker.internal:11434 mes-assistant
```

Inside the container, `localhost` is the container itself, so `OLLAMA_HOST` points the app at Ollama on the host through `host.docker.internal`. This was tested on Docker Desktop for Windows.

Then open http://127.0.0.1:8000/ in your browser.

## Run the tests

```powershell
.\.venv\Scripts\python.exe -m pytest -q
```

The tests do not need Ollama running, because every test that would reach Ollama replaces `ollama.chat`, `ollama.embed` or the search function with a fake.

## Run the evaluations

This needs Ollama running, with the two models above pulled.

```powershell
.\.venv\Scripts\python.exe run_evals.py
.\.venv\Scripts\python.exe run_evals.py many
```

The second command runs each case five times and prints a pass rate per case.

## Evaluation results

The evaluation suite has 8 cases. On the first six cases, `llama3.2` passed 20 of 30 runs and `qwen2.5:3b` passed 30 of 30, which is why the app uses `qwen2.5:3b`. With the current 8 cases, `qwen2.5:3b` passes 40 of 40 runs at temperature 0; because temperature 0 makes the five repeated runs nearly identical, this is closer to 8 independent trials than 40.

## Known limitations

- The evaluation set is small (8 cases) and checks the tool used plus words the reply must or must not contain, not whether the whole answer is correct.
- The `LASER-01` case only catches invented incidents that contain certain forbidden words, and an empty reply would pass it.
- The 3B model sometimes summarises wrongly (for example, it said two open incidents were both "in progress" when one was "open"), and because the SOP search returns two sections, an answer may include a second, unrelated procedure.
- The web page shows markdown symbols such as `**` literally, and its JavaScript has no automated tests.
- The data is a small fixed sample in `mes_data.py` and the SOP is a short demo document, not a real database.
- The app has no authentication and is a demo, not production software.
- The Docker setup was tested only on Docker Desktop for Windows, and its image also contains pytest because `requirements.txt` is a full pip freeze.
