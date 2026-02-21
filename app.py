from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from transformers import pipeline

# Create FastAPI app
app = FastAPI(title="Sentiment Analysis API")

# Load pretrained sentiment model (local or HF model)
sentiment_model = pipeline(
    "sentiment-analysis", 
    #model="./model"  # or "distilbert-base-uncased-finetuned-sst-2-english"
    model="distilbert-base-uncased-finetuned-sst-2-english"
)

# Define input format
class TextInput(BaseModel):
    text: str

# Root endpoint for testing
@app.get("/")
def root():
    return {"message": "Sentiment Analysis API is running!"}

# API endpoint
@app.post("/predict")
def predict(input: TextInput):
    """
    Accepts JSON: {"text": "some text"}
    Returns sentiment prediction with label and score
    """
    if not input.text.strip():
        raise HTTPException(status_code=400, detail="Input text cannot be empty")
    
    # Run sentiment analysis
    output = sentiment_model(input.text)[0]  # take first result
    return {"label": output["label"], "score": float(output["score"])}
