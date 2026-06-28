# VibePost ✨

> Dump a raw feeling. Get a structured Instagram post. Offline. CPU-only.

## Problem

Creators often have raw feelings but cannot quickly turn them into clean social media content.

VibePost takes messy unstructured text like a feeling, thought, or mood and converts it into structured Instagram-ready output.

## What It Does

Input:

```text
ugh it is raining outside and I feel so empty, cold coffee, everything feels grey
```

Output:

```json
{
  "vibe": "moody",
  "caption": "some days the rain says everything you can't. 🌧️",
  "hashtags": ["#moody", "#rainyday", "#feelings"],
  "style": "dark-minimal",
  "char_count": 48
}
```

## CPU Runtime Declaration

* Runtime: llama.cpp through llama-cpp-python
* Model: Phi-3 Mini GGUF quantized model
* GPU/CUDA: Not used
* Storage: SQLite local database
* UI: Gradio web app

## Offline Proof

The app works with Wi-Fi turned off.
No cloud API is required for the core feature.

## Setup

```bash
pip install -r requirements.txt
python app.py
```

## License

GPL-3.0 strong copyleft license.
