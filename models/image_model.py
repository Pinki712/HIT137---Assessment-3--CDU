from models.base_model import BaseModel
from utils.decorators import log_call, timeit
from transformers import pipeline
from PIL import Image
import os

class ImageModel1(BaseModel):
    """Vision Transformer (ViT) Image Classification Model"""

    def __init__(self):
        super().__init__(
            "Vision Transformer (ViT)", 
            "Computer Vision", 
            "Google's Vision Transformer model trained on ImageNet-21k and fine-tuned on ImageNet-1k. Classifies images into 1000 different categories including animals, objects, and scenes."
        )
        self.classifier = pipeline(
            "image-classification",
            model="google/vit-base-patch16-224"
        )

    @log_call
    @timeit
    def predict(self, image_path):
        try:
            if not os.path.exists(image_path):
                return "Error: Image file not found"
            image = Image.open(image_path)
            results = self.classifier(image)
            top_result = results[0]
            return f"Detected: {top_result['label']} (confidence: {top_result['score']:.2f})"
        except Exception as e:
            return f"Error processing image: {str(e)}"

class ImageModel2(BaseModel):
    """MobileNet Image Classification Model"""

    def __init__(self):
        super().__init__(
            "MobileNetV2 Image Classifier", 
            "Computer Vision", 
            "Lightweight MobileNetV2 model optimized for mobile devices. Trained on ImageNet dataset to classify images into 1000 categories with efficient computation."
        )
        self.classifier = pipeline(
            "image-classification",
            model="google/mobilenet_v2_1.0_224"
        )

    @log_call
    @timeit
    def predict(self, image_path):
        try:
            if not os.path.exists(image_path):
                return "Error: Image file not found"
            image = Image.open(image_path)
            results = self.classifier(image)
            top_result = results[0]
            return f"Detected: {top_result['label']} (confidence: {top_result['score']:.2f})"
        except Exception as e:
            return f"Error processing image: {str(e)}"
