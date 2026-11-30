# DeepSeek R1 (v1.1.6) — Portable CUDA / FP8 Inference Launcher (build 3c013248)
import os
import json

DEFAULT_STUDIO_CONFIG = {
    "studio": "DeepSeek R1",
    "version": "v1.1.6",
    "build_id": "3c013248",
    "precision": "fp8_e4m3fn",
    "attention_backend": "flash_attention_2",
    "vram_offload_mode": "balanced",
    "listen_host": "127.0.0.1",
    "listen_port": 7860,
}

def load_runtime_config(path: str = "config/settings.json") -> dict:
    if os.path.exists(path):
        with open(path, "r", encoding="utf-8") as fp:
            return json.load(fp)
    return DEFAULT_STUDIO_CONFIG
