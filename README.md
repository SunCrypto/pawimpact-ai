# PawImpact AI
Small gifts for foster homes. This static demo uses fictional records and never charges a card.

## Run
Open deliverables/pawimpact-v2/index.html in a modern browser or serve that folder with python3 -m http.server 8080 --bind 127.0.0.1 --directory deliverables/pawimpact-v2. Use a fresh browser profile for the written walkthrough. Clear site data to remove saved preferences. Do not enter personal information.

## Reproduce
* Run allocation.ipynb top to bottom with Python 3.11 and the standard library. It trains the care classifier and exports browser_model. Save that string as care.js to replace the supplied weights. It also reproduces the synthetic gift comparison and economic scenarios.
* Run python3 scripts/pawimpact_validation.py to verify portrait hashes and repeat the allocation audit.
* For browser tests, install Playwright for Python with its Chromium browser and run python3 scripts/browser.py. It captures screenshots and raw video in captures.
* Optional vision check requires Pillow and an already resident local Ollama qwen2.5vl:7b on loopback port 11434. Run python3 scripts/pawimpact_thumbnail_qa.py. Cached predictions are supplied so the app needs no inference server.
* The five portraits are original synthetic outputs. scripts/pawimpact_photos.py records prompts and seeds for optional offline CPU regeneration with cached runwayml/stable-diffusion-v1-5, PyTorch, diffusers, transformers and safetensors. Generation can vary by environment. Recheck labels and fingerprints before changing any assets.
* Original app and evaluation code. No model weights, real listings or donor data distributed. See WRITEUP.md for limitations. The narrated walkthrough uses Piper en_US-ljspeech-high. Stable Diffusion model card https://huggingface.co/stable-diffusion-v1-5/stable-diffusion-v1-5 and Qwen model card https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
