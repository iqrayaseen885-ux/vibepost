# VibePost — Spec Kit

## Project Title

VibePost

## Problem Statement

Many students, creators, and small business owners want to post on social media but struggle to convert raw emotions or thoughts into polished captions.

## Input

Unstructured text written by the user.

Examples:

* feeling lonely on a rainy day
* working hard but nobody notices
* peaceful morning with coffee
* healing slowly after a hard time

## Processing Pipeline

1. User enters raw feeling or thought.
2. Local CPU model reads the text.
3. App detects the emotional vibe.
4. App generates structured Instagram content.
5. Output is validated as JSON.
6. Result is saved locally in SQLite.
7. User can copy the final post.

## Output Schema

```json
{
  "vibe": "string",
  "caption": "string",
  "hashtags": ["string"],
  "style": "string",
  "char_count": 0
}
```

## Offline and CPU Rules

* No GPU or CUDA.
* No online API for core generation.
* Model runs locally using CPU.
* Data is stored locally.
