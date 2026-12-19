from transformers import AutoTokenizer, AutoModelForSequenceClassification, pipeline
import torch

class MLClassifier:
    def __init__(self):
        print("Loading ML prompt-injection classifier (first run downloads ~700MB)...")
        model_name = "protectai/deberta-v3-base-prompt-injection-v2"
        device = 0 if torch.cuda.is_available() else -1
        try:
            tokenizer = AutoTokenizer.from_pretrained(model_name)
            model     = AutoModelForSequenceClassification.from_pretrained(model_name)
            self.classifier = pipeline(
                "text-classification",
                model=model,
                tokenizer=tokenizer,
                truncation=True,
                max_length=512,
                device=device
            )
            self.ready = True
            print("✓ ML classifier loaded")
        except Exception as e:
            print(f"✗ ML classifier failed to load — running without it: {e}")
            self.classifier = None
            self.ready = False

    def predict(self, text: str) -> dict:
        if not self.ready or not text.strip():
            return {"label": "UNAVAILABLE", "score": 0.0, "is_injection": False}
        try:
            result = self.classifier(text[:2000])[0]
            label  = str(result["label"]).upper()
            score  = float(result["score"])
            is_injection = label in ("INJECTION", "LABEL_1", "1", "MALICIOUS")
            return {"label": label, "score": score, "is_injection": is_injection}
        except Exception as e:
            print(f"✗ ML classifier inference error: {e}")
            return {"label": "ERROR", "score": 0.0, "is_injection": False}