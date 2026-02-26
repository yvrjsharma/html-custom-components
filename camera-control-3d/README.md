# 3D Camera Control Viewer

An interactive 3D camera orbit viewer built as a `gr.HTML` component for Gradio 6. Features a d-pad and zoom HUD overlaid on an image preview, wired to Qwen Image Edit with Lightning and Multi-Angle LoRAs for generating novel viewpoints.

## Features

- **D-pad camera controls** — Rotate azimuth (left/right), adjust elevation (up/down)
- **Zoom controls** — Step through close-up / medium / wide shot distances
- **HUD overlay** — Controls and readout fade in on hover over the image
- **Multi-angle generation** — Generates new views using Qwen Image Edit 2511 + Lightning LoRA + Multi-Angle LoRA
- **Gallery** — Collects all generated views in an expandable gallery
- **ZeroGPU support** — Decorated with `@spaces.GPU` for HuggingFace Spaces deployment

## Run Locally

> Requires a CUDA GPU with enough VRAM for the Qwen Image Edit model.

```bash
pip install gradio>=6.0 torch diffusers transformers accelerate spaces pillow numpy
python camera_control_app_rethink.py
```

Then open http://127.0.0.1:7860 in your browser.

## Run on HuggingFace Spaces

This app is designed for [ZeroGPU Spaces](https://huggingface.co/docs/hub/spaces-zerogpu). Upload `camera_control_app_rethink.py` as `app.py` to a Gradio Space with GPU enabled.

## Camera Parameters

| Parameter | Values |
|-----------|--------|
| **Azimuth** | 0° (front) → 45° steps → 315° (front-left) |
| **Elevation** | -30° (low angle) → 0° (eye level) → 60° (high angle) |
| **Distance** | 0.6× (close-up), 1.0× (medium), 1.8× (wide) |
