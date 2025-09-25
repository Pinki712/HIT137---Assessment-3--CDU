# HIT137 Assignment 3 - AI Model GUI

## Project Overview
A Tkinter-based GUI application demonstrating Object-Oriented Programming concepts while integrating Hugging Face AI models for text and image classification.

## Features
- **Text Classification**: DistilBERT Sentiment Analysis & RoBERTa Emotion Classification
- **Image Classification**: Vision Transformer (ViT) & MobileNetV2
- **Mode Switching**: Toggle between text and image processing
- **Model Selection**: Dropdown to choose between different models
- **File Browser**: Select images for classification
- **Real-time Results**: Display model predictions with confidence scores

## OOP Concepts Implemented
1. **Multiple Inheritance** - TkinterAIApp inherits from tk.Tk and WidgetsMixin
2. **Encapsulation** - Protected attributes in BaseModel
3. **Polymorphism** - Different predict() implementations
4. **Method Overriding** - BaseModel.predict() overridden in subclasses
5. **Multiple Decorators** - @log_call and @timeit on predict methods
6. **Abstract Base Class** - BaseModel enforces interface

## Installation
```bash
pip install -r requirements.txt
```

## Usage
```bash
python main.py
```

## Models Used
### Text Classification
- **DistilBERT**: Sentiment analysis (positive/negative)
- **RoBERTa**: Emotion classification (6 emotions)

### Image Classification  
- **Vision Transformer (ViT)**: Google's transformer-based image classifier
- **MobileNetV2**: Lightweight mobile-optimized classifier

## Team Members
[Add team member names and contributions here]