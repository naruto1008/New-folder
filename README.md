# LLM Project - Starter Kit

## What's included
- `train_lora.py` — LoRA fine-tuning starter script
- `inference_api.py` — FastAPI inference server that loads a base model and a PEFT adapter
- `Dockerfile` and `docker-compose.yml`
- `requirements.txt`
- sample `data/train.jsonl`
- `models/` directory (empty placeholder)

## Quick start (local, GPU recommended)
1. Install dependencies:
   ```
   pip install -r requirements.txt
   ```
   If you have a CUDA GPU, install a matching PyTorch wheel per https://pytorch.org.

2. Prepare your dataset:
   Place `train.jsonl` and optionally `val.jsonl` in the `data/` folder.
   Each line should be a JSON object with `instruction`, `input`, and `output` fields.

3. Train:
   ```
   python train_lora.py
   ```
   Set env vars to override defaults, e.g.:
   ```
   BASE_MODEL=meta-llama/Llama-2-7b-chat-hf BATCH_SIZE=2 EPOCHS=3 python train_lora.py
   ```

4. Serve:
   ```
   uvicorn inference_api:app --host 0.0.0.0 --port 8000
   ```
   POST JSON `{ "prompt": "Hello", "max_new_tokens":128 }` to `/generate`.

## Docker
- Build & run with docker-compose (requires NVIDIA runtime for GPU):
  ```
  docker-compose up --build
  ```

## Notes & caveats
- This starter kit does NOT include model weights.
- Choose a base model you have rights to use and that fits your compute budget.
- For CPU-only usage remove `load_in_8bit=True` and adapt `device_map`.
- Add input sanitization, rate-limiting, and safety filters before public deployment.

## License & attribution
Check licenses of any base model and datasets you use.
