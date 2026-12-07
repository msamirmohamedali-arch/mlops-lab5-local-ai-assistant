# Local AI Coding Assistant

**Student:** Mohammed Samir Mohamed  
**Student ID:** 221002164  
**Course:** Machine Learning Operations — Lab 5

A local coding assistant built with **Ollama** and a **Gradio** interface. The selected coding model is `qwen2.5-coder:1.5b`. Inference runs through the Ollama service on the machine running this project; the app does not call Ollama Cloud or require an API key.

## Requirements

- Python 3.10 or newer
- Ollama installed and running ([ollama.com](https://ollama.com))
- Enough memory for the selected model; if it is too large for your device, use a smaller model and set `OLLAMA_MODEL` accordingly.

## Run locally

### macOS / Linux

```bash
ollama pull qwen2.5-coder:1.5b
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python app/main.py
```

### Windows PowerShell

```powershell
ollama pull qwen2.5-coder:1.5b
py -m venv .venv
.\.venv\Scripts\Activate.ps1
py -m pip install -r requirements.txt
py app/main.py
```

Open <http://127.0.0.1:7860>, enter a coding prompt, and click **Submit**. Ollama must remain running in the background.

To use a different Ollama coding model, pull it and override the model name. For example:

```bash
ollama pull qwen2.5-coder:0.5b
OLLAMA_MODEL=qwen2.5-coder:0.5b python app/main.py
```

On Windows PowerShell:

```powershell
$env:OLLAMA_MODEL = "qwen2.5-coder:0.5b"
py app/main.py
```

## Project structure

```text
app/main.py       Gradio UI and Ollama chat integration
requirements.txt  Python dependencies
screenshots/      Screenshot of a successful app interaction
```

## Model note

The assignment allows either a thinking/chat model or a coding model. This project selects the coding model `qwen2.5-coder:1.5b` from the Ollama library. Download it once with `ollama pull qwen2.5-coder:1.5b` before starting the app.
