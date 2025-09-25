import tkinter as tk
from tkinter import filedialog, messagebox
from gui.widgets import WidgetsMixin
from models.text_model import TextModel1, TextModel2
from models.image_model import ImageModel1, ImageModel2
from utils.explanation import get_model_explanation, get_oop_explanations

class TkinterAIApp(tk.Tk, WidgetsMixin):
    """Main App using Multiple Inheritance (Tk + WidgetsMixin)"""

    def __init__(self):
        super().__init__()
        self.title("HIT137 Assignment 3 - AI Model GUI")
        self.geometry("1000x700")
        
        # Initialize models
        self.text_model1 = TextModel1()
        self.text_model2 = TextModel2()
        self.image_model1 = ImageModel1()
        self.image_model2 = ImageModel2()
        
        # Current mode and selected file
        self.current_mode = "text"  # "text" or "image"
        self.selected_file = None
        
        self.create_widgets()
        self.switch_to_text_mode()

    def switch_to_text_mode(self):
        self.current_mode = "text"
        self.mode_label.config(text="Current Mode: Text Classification")
        self.model_dropdown.config(values=["DistilBERT Sentiment", "RoBERTa Emotion"])
        self.model_var.set("DistilBERT Sentiment")
        self.input_label.config(text="Enter text to analyze:")
        self.browse_btn.config(state="disabled")
        self.input_text.config(state="normal")
        self.input_text.delete(1.0, "end")
        self.input_text.insert("end", "Type your text here...")
        self.load_model()

    def switch_to_image_mode(self):
        self.current_mode = "image"
        self.mode_label.config(text="Current Mode: Image Classification")
        self.model_dropdown.config(values=["Vision Transformer (ViT)", "MobileNetV2"])
        self.model_var.set("Vision Transformer (ViT)")
        self.input_label.config(text="Select an image file:")
        self.browse_btn.config(state="normal")
        self.input_text.config(state="disabled")
        self.input_text.delete(1.0, "end")
        self.selected_file = None
        self.load_model()

    def get_current_model(self, model_name):
        if self.current_mode == "text":
            return self.text_model1 if model_name == "DistilBERT Sentiment" else self.text_model2
        else:
            return self.image_model1 if model_name == "Vision Transformer (ViT)" else self.image_model2

    def load_model(self):
        model_name = self.model_var.get()
        model = self.get_current_model(model_name)
        info = model.get_info()
        
        self.info_text.delete(1.0, "end")
        self.info_text.insert("end", f"Model: {info['name']}\n")
        self.info_text.insert("end", f"Category: {info['category']}\n\n")
        self.info_text.insert("end", get_model_explanation(model_name))
        self.info_text.insert("end", "\n" + get_oop_explanations())

    def browse_file(self):
        if self.current_mode == "image":
            file_path = filedialog.askopenfilename(
                title="Select an image",
                filetypes=[("Image files", "*.jpg *.jpeg *.png *.bmp *.gif *.tiff")]
            )
            if file_path:
                self.selected_file = file_path
                self.input_text.config(state="normal")
                self.input_text.delete(1.0, "end")
                self.input_text.insert("end", f"Selected: {file_path}")
                self.input_text.config(state="disabled")

    def run_model1(self):
        model_name = self.model_var.get()
        model = self.get_current_model(model_name)
        
        if self.current_mode == "text":
            user_input = self.input_text.get("1.0", "end").strip()
            if user_input == "Type your text here..." or not user_input:
                messagebox.showwarning("Input Required", "Please enter some text to analyze.")
                return
            result = model.predict(user_input)
        else:
            if not self.selected_file:
                messagebox.showwarning("File Required", "Please select an image file.")
                return
            result = model.predict(self.selected_file)
        
        self.output_display.insert("end", f"[{model.get_info()['name']}] {result}\n")
        self.output_display.see("end")

    def run_model2(self):
        # Switch to the other model and run
        current_model = self.model_var.get()
        if self.current_mode == "text":
            other_model = "RoBERTa Emotion" if current_model == "DistilBERT Sentiment" else "DistilBERT Sentiment"
        else:
            other_model = "MobileNetV2" if current_model == "Vision Transformer (ViT)" else "Vision Transformer (ViT)"
        
        model = self.get_current_model(other_model)
        
        if self.current_mode == "text":
            user_input = self.input_text.get("1.0", "end").strip()
            if user_input == "Type your text here..." or not user_input:
                messagebox.showwarning("Input Required", "Please enter some text to analyze.")
                return
            result = model.predict(user_input)
        else:
            if not self.selected_file:
                messagebox.showwarning("File Required", "Please select an image file.")
                return
            result = model.predict(self.selected_file)
        
        self.output_display.insert("end", f"[{model.get_info()['name']}] {result}\n")
        self.output_display.see("end")

    def clear_output(self):
        self.output_display.delete("1.0", "end")
