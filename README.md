# HTML Custom Components

Custom interactive components for [Gradio 6](https://www.gradio.app/) built using the `gr.HTML` subclassing pattern. Each component lives in its own directory and can be run as a standalone Gradio app.

## Components

| Component | Description |
|-----------|-------------|
| [**Rich Textbox**](rich-textbox/) | A rich text editor with formatting toolbar — bold, italic, underline, strikethrough, text/highlight colors, emojis, hyperlinks, lists, blockquotes, and code blocks. |
| [**Autocomplete Textbox**](autocomplete-textbox/) | Gmail-style AI autocomplete powered by HF Inference API. Shows ghost-text suggestions as you type; press Tab to accept. |
| [**3D Camera Control**](camera-control-3d/) | An interactive 3D camera orbit viewer with d-pad and zoom controls, wired to Qwen Image Edit for multi-angle image generation. |

## Quick Start

```bash
pip install -r requirements.txt

# Run any component
python rich-textbox/rich_textbox.py
python autocomplete-textbox/autocomplete_demo.py
python camera-control-3d/camera_control_app_rethink.py
```

## How It Works

All components extend `gr.HTML` using Gradio 6's custom HTML component pattern:

```python
class MyComponent(gr.HTML):
    def __init__(self, **kwargs):
        super().__init__(
            html_template="...",   # Static HTML structure
            css_template="...",    # Auto-scoped CSS
            js_on_load="...",      # Client-side interactivity
            **kwargs,
        )
```

See the [Gradio Custom HTML Components Guide](https://www.gradio.app/guides/custom-HTML-components) for more details.
