import tkinter as tk
from tkinter import scrolledtext, filedialog, messagebox
import re
import pyperclip  # pip install pyperclip

class TextCleaner:
    def __init__(self, root):
        self.root = root
        self.setup_ui()
        
    def setup_ui(self):
        self.root.title("Automated Text Cleaner")
        self.root.geometry("700x500")
        self.root.rowconfigure(1, weight=1)
        self.root.rowconfigure(4, weight=1)
        self.root.columnconfigure(0, weight=1)
        
        # Input section
        input_frame = tk.Frame(self.root)
        input_frame.grid(row=0, column=0, sticky="ew", padx=10, pady=5)
        input_frame.columnconfigure(0, weight=1)
        
        tk.Label(input_frame, text="Enter text with <span> tags:").grid(row=0, column=0, sticky="w")
        
        button_frame = tk.Frame(input_frame)
        button_frame.grid(row=0, column=1, sticky="e")
        
        tk.Button(button_frame, text="Load File", command=self.load_file).pack(side=tk.LEFT, padx=2)
        tk.Button(button_frame, text="Paste", command=self.paste_text).pack(side=tk.LEFT, padx=2)
        tk.Button(button_frame, text="Clear", command=self.clear_input).pack(side=tk.LEFT, padx=2)
        
        self.text_input = scrolledtext.ScrolledText(self.root, wrap=tk.WORD, width=50, height=10)
        self.text_input.grid(row=1, column=0, padx=10, pady=5, sticky="nsew")
        
        # Auto-clean and auto-copy options
        self.auto_clean_var = tk.BooleanVar(value=True)
        self.auto_copy_var = tk.BooleanVar(value=True)
        auto_frame = tk.Frame(self.root)
        auto_frame.grid(row=2, column=0, pady=5)
        
        tk.Checkbutton(auto_frame, text="Auto-clean on text change", 
                      variable=self.auto_clean_var, command=self.toggle_auto_clean).pack(side=tk.LEFT)
        
        tk.Checkbutton(auto_frame, text="Auto-copy cleaned text", 
                      variable=self.auto_copy_var).pack(side=tk.LEFT, padx=10)
        
        tk.Button(auto_frame, text="Clean Now", command=self.remove_span_tags).pack(side=tk.LEFT, padx=10)
        
        # Output section
        output_frame = tk.Frame(self.root)
        output_frame.grid(row=3, column=0, sticky="ew", padx=10, pady=5)
        output_frame.columnconfigure(0, weight=1)
        
        tk.Label(output_frame, text="Cleaned text:").grid(row=0, column=0, sticky="w")
        
        output_button_frame = tk.Frame(output_frame)
        output_button_frame.grid(row=0, column=1, sticky="e")
        
        tk.Button(output_button_frame, text="Copy", command=self.copy_output).pack(side=tk.LEFT, padx=2)
        tk.Button(output_button_frame, text="Save", command=self.save_file).pack(side=tk.LEFT, padx=2)
        
        self.text_output = scrolledtext.ScrolledText(self.root, wrap=tk.WORD)
        self.text_output.grid(row=4, column=0, padx=10, pady=5, sticky="nsew")
        
        # Status label
        self.status_label = tk.Label(self.root, text="Ready", fg="gray")
        self.status_label.grid(row=5, column=0, sticky="w", padx=10, pady=2)
        
        # Bind text change event for auto-cleaning
        self.text_input.bind('<KeyRelease>', self.on_text_change)
        self.text_input.bind('<Button-1>', self.on_text_change)  # For paste via right-click
        
    def remove_span_tags(self):
        input_text = self.text_input.get("1.0", tk.END)
        
        # More comprehensive span tag removal using regex
        # Remove span tags with any attributes
        cleaned_text = re.sub(r'<span[^>]*>', '', input_text)
        cleaned_text = re.sub(r'</span>', '', cleaned_text)
        
        # Optional: Remove other common HTML tags
        # cleaned_text = re.sub(r'<[^>]+>', '', cleaned_text)
        
        self.text_output.delete("1.0", tk.END)
        self.text_output.insert(tk.END, cleaned_text)
        
        # Auto-copy if enabled
        if self.auto_copy_var.get() and cleaned_text.strip():
            try:
                pyperclip.copy(cleaned_text)
                self.status_label.config(text="✓ Cleaned text copied to clipboard", fg="green")
                # Clear status after 2 seconds
                self.root.after(2000, lambda: self.status_label.config(text="Ready", fg="gray"))
            except Exception as e:
                self.status_label.config(text=f"Copy failed: {str(e)}", fg="red")
        
    def on_text_change(self, event=None):
        if self.auto_clean_var.get():
            # Add a small delay to avoid excessive processing
            self.root.after(500, self.remove_span_tags)
    
    def toggle_auto_clean(self):
        if self.auto_clean_var.get():
            self.remove_span_tags()
    
    def load_file(self):
        file_path = filedialog.askopenfilename(
            title="Select text file",
            filetypes=[("Text files", "*.txt"), ("HTML files", "*.html"), ("All files", "*.*")]
        )
        if file_path:
            try:
                with open(file_path, 'r', encoding='utf-8') as file:
                    content = file.read()
                    self.text_input.delete("1.0", tk.END)
                    self.text_input.insert(tk.END, content)
                    if self.auto_clean_var.get():
                        self.remove_span_tags()
            except Exception as e:
                messagebox.showerror("Error", f"Failed to load file: {str(e)}")
    
    def paste_text(self):
        try:
            clipboard_content = pyperclip.paste()
            self.text_input.delete("1.0", tk.END)
            self.text_input.insert(tk.END, clipboard_content)
            if self.auto_clean_var.get():
                self.remove_span_tags()
        except Exception as e:
            messagebox.showerror("Error", f"Failed to paste: {str(e)}")
    
    def clear_input(self):
        self.text_input.delete("1.0", tk.END)
        self.text_output.delete("1.0", tk.END)
        self.status_label.config(text="Ready", fg="gray")
    
    def copy_output(self):
        try:
            output_text = self.text_output.get("1.0", tk.END)
            pyperclip.copy(output_text)
            self.status_label.config(text="✓ Text copied to clipboard", fg="green")
            self.root.after(2000, lambda: self.status_label.config(text="Ready", fg="gray"))
        except Exception as e:
            messagebox.showerror("Error", f"Failed to copy: {str(e)}")
    
    def save_file(self):
        file_path = filedialog.asksaveasfilename(
            title="Save cleaned text",
            defaultextension=".txt",
            filetypes=[("Text files", "*.txt"), ("All files", "*.*")]
        )
        if file_path:
            try:
                with open(file_path, 'w', encoding='utf-8') as file:
                    file.write(self.text_output.get("1.0", tk.END))
                messagebox.showinfo("Success", "File saved successfully!")
            except Exception as e:
                messagebox.showerror("Error", f"Failed to save file: {str(e)}")

if __name__ == "__main__":
    root = tk.Tk()
    app = TextCleaner(root)
    root.mainloop()