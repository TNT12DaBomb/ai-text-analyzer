import torch
from transformers import pipeline

class AIProcessor:
    def __init__(self):
        # Determine device: 0 for NVIDIA GPU, -1 for CPU
        self.device = 0 if torch.cuda.is_available() else -1
        device_label = "GPU" if self.device == 0 else "CPU"
        print(f"[*] Core: Initializing AI Engine on {device_label}")

        # Zero-Shot Classification
        self.classifier = pipeline('zero-shot-classification', model="facebook/bart-large-mnli",
            device=self.device)
        print("[+] Core: All models loaded and ready.")

    def run_inference(self, text):
        # Generate Topic (Zero-Shot)
        candidate_labels = ["Technology", "Politics", "Sports", "Business", "Health", "Entertainment", "Environment", "International Affairs", "Education"]
        class_result = self.classifier(text, candidate_labels=candidate_labels)
        
        return {
            "topic": class_result['labels'][0],
            "confidence": round(class_result['scores'][0] * 100, 1)
        }