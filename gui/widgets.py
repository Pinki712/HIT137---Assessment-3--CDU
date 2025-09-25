import tkinter as tk
from tkinter import filedialog, ttk

class WidgetsMixin:
    """Mixin class for GUI widgets (Multiple Inheritance Demo)"""

    def create_widgets(self):
        # Top navigation bar
        nav_frame = tk.Frame(self, bg="lightgray")
        nav_frame.pack(fill="x", padx=5, pady=5)
        
        tk.Label(nav_frame, text="HIT137 Assignment 3 - AI Model Interface", font=("Arial", 14, "bold"), bg="lightgray").pack(side="left")
        
        tk.Button(nav_frame, text="Text Classification", command=self.switch_to_text_mode, bg="lightblue").pack(side="right", padx=5)
        tk.Button(nav_frame, text="Image Classification", command=self.switch_to_image_mode, bg="lightgreen").pack(side="right", padx=5)
        
        # Mode indicator
        mode_frame = tk.Frame(self)
        mode_frame.pack(fill="x", padx=5, pady=2)
        self.mode_label = tk.Label(mode_frame, text="Current Mode: Text Classification", font=("Arial", 10, "italic"))
        self.mode_label.pack(side="left")

        # Model selection
        model_frame = tk.Frame(self)
        model_frame.pack(fill="x", padx=5, pady=5)

        tk.Label(model_frame, text="Select Model:").pack(side="left")
        self.model_var = tk.StringVar(value="DistilBERT Sentiment")
        self.model_dropdown = ttk.Combobox(model_frame, textvariable=self.model_var, state="readonly")
        self.model_dropdown.pack(side="left", padx=5)
        self.model_dropdown.bind("<<ComboboxSelected>>", lambda e: self.load_model())

        # Main content area
        main_frame = tk.Frame(self)
        main_frame.pack(fill="both", expand=True, padx=5, pady=5)

        # Left side - Input Section
        input_frame = tk.LabelFrame(main_frame, text="Input Section")
        input_frame.pack(side="left", fill="both", expand=True, padx=(0, 5))

        self.input_label = tk.Label(input_frame, text="Enter text to analyze:")
        self.input_label.pack(anchor="w", padx=5, pady=5)

        self.browse_btn = tk.Button(input_frame, text="Browse for Image", command=self.browse_file)
        self.browse_btn.pack(anchor="w", padx=5, pady=2)

        self.input_text = tk.Text(input_frame, height=8, width=50)
        self.input_text.pack(padx=5, pady=5, fill="both", expand=True)

        # Buttons frame
        btn_frame = tk.Frame(input_frame)
        btn_frame.pack(fill="x", padx=5, pady=5)
        
        tk.Button(btn_frame, text="Run Selected Model", command=self.run_model1, bg="lightblue").pack(side="left", padx=5)
        tk.Button(btn_frame, text="Run Other Model", command=self.run_model2, bg="lightcoral").pack(side="left", padx=5)
        tk.Button(btn_frame, text="Clear Output", command=self.clear_output).pack(side="left", padx=5)

        # Right side - Output Section
        output_frame = tk.LabelFrame(main_frame, text="Model Output")
        output_frame.pack(side="right", fill="both", expand=True)

        self.output_display = tk.Text(output_frame, height=8, width=50)
        output_scrollbar = tk.Scrollbar(output_frame, orient="vertical", command=self.output_display.yview)
        self.output_display.configure(yscrollcommand=output_scrollbar.set)
        self.output_display.pack(side="left", fill="both", expand=True, padx=5, pady=5)
        output_scrollbar.pack(side="right", fill="y")

        # Bottom - Info Section
        info_frame = tk.LabelFrame(self, text="Model Information & OOP Concepts")
        info_frame.pack(fill="both", expand=True, padx=5, pady=5)

        self.info_text = tk.Text(info_frame, height=12)
        info_scrollbar = tk.Scrollbar(info_frame, orient="vertical", command=self.info_text.yview)
        self.info_text.configure(yscrollcommand=info_scrollbar.set)
        self.info_text.pack(side="left", fill="both", expand=True, padx=5, pady=5)
        info_scrollbar.pack(side="right", fill="y")
