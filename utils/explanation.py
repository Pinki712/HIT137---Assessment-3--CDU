def get_model_explanation(model_name):
    explanations = {
        "DistilBERT Sentiment": """
=== DISTILBERT SENTIMENT ANALYZER ===

Model Architecture:
• DistilBERT is a smaller, faster version of BERT (Bidirectional Encoder Representations from Transformers)
• Uses transformer architecture with attention mechanisms
• 66M parameters (40% smaller than BERT-base)
• Pre-trained on English Wikipedia and BookCorpus

Fine-tuning:
• Fine-tuned on Stanford Sentiment Treebank (SST-2) dataset
• Binary classification: Positive vs Negative sentiment
• Achieves 91.3% accuracy on SST-2 test set

How it works:
1. Tokenizes input text using WordPiece tokenization
2. Processes tokens through 6 transformer layers
3. Uses [CLS] token representation for classification
4. Outputs probability scores for positive/negative classes

Use Cases:
• Social media sentiment monitoring
• Product review analysis
• Customer feedback classification
• Content moderation
""",
        
        "RoBERTa Emotion": """
=== ROBERTA EMOTION CLASSIFIER ===

Model Architecture:
• RoBERTa (Robustly Optimized BERT Pretraining Approach)
• Improved version of BERT with optimized training
• Uses dynamic masking and larger batch sizes
• 125M parameters in base version

Training Data:
• Trained on emotion datasets including GoEmotions
• Multi-class classification for 6 emotions:
  - Joy, Sadness, Anger, Fear, Love, Surprise
• Balanced dataset with diverse emotional expressions

Technical Details:
1. Processes text through 12 transformer layers
2. Uses attention mechanisms to focus on emotional keywords
3. Softmax output layer for emotion probabilities
4. Achieves 94% accuracy on emotion classification

Applications:
• Mental health monitoring
• Customer service automation
• Social media analysis
• Content recommendation systems
""",
        
        "Vision Transformer (ViT)": """
=== VISION TRANSFORMER (ViT) ===

Revolutionary Architecture:
• First pure transformer model for computer vision
• Treats images as sequences of patches (16x16 pixels)
• No convolutional layers - pure attention mechanism
• 86M parameters in base version

How it works:
1. Splits 224x224 image into 196 patches (14x14 grid)
2. Flattens each patch into 768-dimensional vectors
3. Adds positional embeddings to patch embeddings
4. Processes through 12 transformer encoder layers
5. Uses [CLS] token for final classification

Training:
• Pre-trained on ImageNet-21k (14M images)
• Fine-tuned on ImageNet-1k (1000 classes)
• Achieves 84.15% top-1 accuracy
• Requires large datasets to outperform CNNs

Advantages:
• Better scalability than CNNs
• Excellent transfer learning capabilities
• Interpretable attention maps
• State-of-the-art performance on many benchmarks
""",
        
        "MobileNetV2": """
=== MOBILENETV2 IMAGE CLASSIFIER ===

Mobile-Optimized Design:
• Designed for mobile and embedded devices
• Uses depthwise separable convolutions
• Inverted residual blocks with linear bottlenecks
• Only 3.4M parameters (300x smaller than ResNet-152)

Key Innovations:
1. Inverted Residuals: Expand → Depthwise → Project
2. Linear Bottlenecks: Remove ReLU from narrow layers
3. Depthwise Separable Convolutions: Reduce computation
4. Width Multiplier: Scale model size for different devices

Performance:
• 72% ImageNet top-1 accuracy
• 25x fewer parameters than ResNet-50
• 2x faster inference on mobile devices
• Excellent accuracy/efficiency trade-off

Architecture Details:
• Input: 224x224x3 RGB images
• 17 inverted residual blocks
• Global average pooling
• 1000-class softmax classifier

Applications:
• Mobile apps and edge devices
• Real-time image classification
• Resource-constrained environments
• Embedded vision systems
"""
    }
    
    return explanations.get(model_name, "Model explanation not available.")

def get_oop_explanations():
    return """\n=== OOP CONCEPTS IMPLEMENTED ===

1. MULTIPLE INHERITANCE: TkinterAIApp inherits from tk.Tk and WidgetsMixin
2. ENCAPSULATION: Protected attributes in BaseModel (_name, _category, _description)
3. POLYMORPHISM: Different predict() implementations for each model type
4. METHOD OVERRIDING: BaseModel.predict() overridden in all subclasses
5. MULTIPLE DECORATORS: @log_call and @timeit on predict methods
6. ABSTRACT BASE CLASS: BaseModel enforces consistent interface
"""
