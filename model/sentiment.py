from transformers import pipeline

# Load pretrained sentiment model
sentiment_model = pipeline("sentiment-analysis", model="distilbert-base-uncased-finetuned-sst-2-english")

# Optional: save locally
sentiment_model.save_pretrained("./model")