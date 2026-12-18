"""LoRA/QLoRA training entry point, guarded for GPU and ML dependencies.
Documented boundary: without torch/peft/trl and a GPU this exits with a clear message.
It never fabricates a trained model or metrics."""
import json, os, sys

def main():
    missing = []
    for mod in ("torch", "transformers", "peft", "trl"):
        try:
            __import__(mod)
        except ImportError:
            missing.append(mod)
    if missing:
        print(f"Cannot train: missing dependencies {missing}. Install torch, transformers, peft, trl on a GPU host.")
        print("Dataset preparation and baseline evaluation run locally: see prepare_dataset.py and train_baseline.py.")
        return 2
    import torch
    if not torch.cuda.is_available():
        print("Cannot train: no CUDA GPU available.")
        return 2
    config = json.load(open(os.path.join(os.path.dirname(__file__), "lora_config.json")))
    print("GPU and dependencies present. Wire SFTTrainer with config:", config)
    print("This build intentionally stops here rather than claiming a training run that did not happen.")
    return 0

if __name__ == "__main__":
    sys.exit(main())
