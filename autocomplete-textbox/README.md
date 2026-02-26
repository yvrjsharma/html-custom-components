# Autocomplete Textbox

A Gmail-style AI autocomplete textbox built as a custom `gr.HTML` component for Gradio 6. Shows ghost-text suggestions as you type, powered by HF Inference API.

## Features

- **Ghost text suggestions** — Gray completion text appears inline after you stop typing
- **Tab to accept** — Press Tab to insert the suggestion into your text
- **Esc to dismiss** — Press Escape to clear the current suggestion
- **Model selection** — Choose from Qwen 2.5 7B, Qwen 2.5 Coder 7B, Llama 3.1 8B, or Mistral 7B
- **Debounced requests** — API calls fire after 600ms of inactivity to avoid excessive requests
- **Status indicator** — Shows connection state, loading, and errors

## Run

```bash
pip install gradio>=6.0
python autocomplete_demo.py
```

Then open http://127.0.0.1:7860 in your browser.

You will need a [Hugging Face token](https://huggingface.co/settings/tokens) with Inference API access. Paste it into the token field in the UI.

## Usage in Your App

```python
import gradio as gr
from autocomplete_textbox import AutocompleteTextbox

with gr.Blocks() as demo:
    editor = AutocompleteTextbox(
        placeholder="Start typing...",
    )

demo.launch()
```

## How It Works

1. User types text in the textarea
2. After a 600ms pause, the last 1000 characters are sent to `https://router.huggingface.co/v1/chat/completions`
3. The model generates a short continuation
4. The suggestion is displayed as gray ghost text overlaid after the cursor position
5. Tab accepts it, Escape dismisses it, any other typing clears it
