# Rich Textbox

A rich text editor built as a custom `gr.HTML` component for Gradio 6. Provides a full formatting toolbar similar to lightweight WYSIWYG editors.

## Features

- **Text formatting** — Bold, Italic, Underline, Strikethrough
- **Colors** — Text color and highlight/background color with a 24-color preset palette
- **Lists** — Ordered and unordered lists
- **Blockquote** — Block quoting with styled left border
- **Code** — Inline code and multi-line code blocks
- **Links** — Hyperlink insertion with URL popup
- **Emojis** — Emoji picker with 40 common emojis
- **Keyboard shortcuts** — Ctrl+B / Ctrl+I / Ctrl+U, Escape to exit block formatting

## Run

```bash
pip install gradio>=6.0
python rich_textbox.py
```

Then open http://127.0.0.1:7860 in your browser.

## Usage in Your App

```python
import gradio as gr
from rich_textbox import RichTextbox

with gr.Blocks() as demo:
    editor = RichTextbox(
        value="<p>Hello <b>world</b>!</p>",
        label="My Editor",
        placeholder="Type here...",
    )
    # The value is raw HTML
    editor.change(fn=lambda html: print(html), inputs=editor)

demo.launch()
```
