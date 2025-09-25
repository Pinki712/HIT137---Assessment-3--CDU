from models.base_model import BaseModel
from utils.decorators import log_call, timeit
from transformers import pipeline

class TextModel1(BaseModel):
    """DistilBERT Sentiment Analysis Model"""

    def __init__(self):
        super().__init__(
            "DistilBERT Sentiment Analyzer", 
            "Text Classification", 
            "Fine-tuned DistilBERT model for binary sentiment classification (positive/negative) on movie reviews from Stanford Sentiment Treebank dataset."
        )
        self.classifier = pipeline(
            "sentiment-analysis",
            model="distilbert-base-uncased-finetuned-sst-2-english"
        )

    @log_call
    @timeit
    def predict(self, user_input):
        if not user_input.strip():
            return "Error: Please enter some text"
        results = self.classifier(user_input)
        top_result = results[0]
        return f"Sentiment: {top_result['label']} (confidence: {top_result['score']:.2f})"

class TextModel2(BaseModel):
    """RoBERTa Emotion Classification Model"""

    def __init__(self):
        super().__init__(
            "RoBERTa Emotion Classifier", 
            "Text Classification", 
            "RoBERTa model trained to classify emotions in text into 6 categories: sadness, joy, love, anger, fear, and surprise."
        )
        self.classifier = pipeline(
            "text-classification",
            model="j-hartmann/emotion-english-distilroberta-base"
        )

    @log_call
    @timeit
    def predict(self, user_input):
        if not user_input.strip():
            return "Error: Please enter some text"
        results = self.classifier(user_input)
        top_result = results[0]
        return f"Emotion: {top_result['label']} (confidence: {top_result['score']:.2f})"
