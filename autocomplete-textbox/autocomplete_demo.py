import gradio as gr
from autocomplete_textbox import AutocompleteTextbox

with gr.Blocks(title="AI Autocomplete") as demo:
    AutocompleteTextbox(
        placeholder="Start typing here... suggestions will appear in gray after you pause.",
    )

demo.launch()
