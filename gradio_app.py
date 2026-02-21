import gradio as gr
from transformers import pipeline

model = pipeline("sentiment-analysis", model="./model")

def analyze(text):
    result = model(text)
    return result[0]['label'], float(result[0]['score'])

iface = gr.Interface(fn=analyze,
                     inputs="text",
                     outputs=["text", "number"],
                     title="Sentiment Analysis",
                     description="Enter text to get sentiment (POSITIVE/NEGATIVE)")

iface.launch(server_name="0.0.0.0", server_port=7860)