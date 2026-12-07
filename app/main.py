"""Local coding assistant powered by Ollama and Gradio."""

import os

import gradio as gr
import ollama

MODEL_NAME = os.getenv("OLLAMA_MODEL", "qwen2.5-coder:1.5b")
SYSTEM_PROMPT = (
    "You are a helpful coding assistant. Give correct, secure, concise answers. "
    "When writing code, use clear formatting and explain important choices. "
    "If a request is ambiguous, state a reasonable assumption."
)


def generate_answer(prompt: str) -> str:
    """Generate a coding answer with the configured locally served Ollama model."""
    if not prompt or not prompt.strip():
        return "Please enter a coding question or task."

    try:
        response = ollama.chat(
            model=MODEL_NAME,
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": prompt.strip()},
            ],
            stream=False,
        )
        return response.message.content or "The model returned an empty response."
    except ollama.ResponseError as exc:
        if exc.status_code == 404:
            return (
                f"Model '{MODEL_NAME}' was not found. Download it first with:\n"
                f"ollama pull {MODEL_NAME}"
            )
        return f"Ollama error ({exc.status_code}): {exc.error}"
    except Exception as exc:
        return (
            "Could not connect to Ollama. Confirm Ollama is installed and running, "
            f"then retry. Details: {exc}"
        )


demo = gr.Interface(
    fn=generate_answer,
    inputs=gr.Textbox(
        lines=4,
        label="Coding prompt",
        placeholder="Example: Write a Python function that checks whether a string is a palindrome.",
    ),
    outputs=gr.Markdown(label="Assistant response"),
    title="Local AI Coding Assistant",
    description=(
        f"Powered by **{MODEL_NAME}** through Ollama. "
        "Prompts are sent to your local Ollama server; no cloud API key is used."
    ),
    examples=[
        "Write a Python function that checks whether a string is a palindrome.",
        "Explain the difference between a Python list and a tuple with examples.",
    ],
    flagging_mode="never",
)

if __name__ == "__main__":
    demo.launch(server_name="127.0.0.1", server_port=7860)
