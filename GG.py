import os
import tkinter as tk
from tkinter import messagebox, scrolledtext, filedialog

def rename_text():
    names = name_entry.get("1.0", tk.END).strip().split("\n")
    skus = sku_entry.get("1.0", tk.END).strip().split("\n")
    
    if len(names) != len(skus):
        messagebox.showerror("Error", "The number of names and SKUs must match")
        return
    
    formatted_texts = [f"{name.replace(' ', '-')}-{sku}" for name, sku in zip(names, skus)]
    
    # Show the formatted names and SKUs in the output field
    output_text.config(state=tk.NORMAL)
    output_text.insert(tk.END, "\n" + "\n".join(formatted_texts))
    output_text.config(state=tk.DISABLED)
    
    # Ensure folder path is provided
    if not folder_path.get():
        messagebox.showerror("Error", "Please select a folder first.")
        return
    
    try:
        image_files = [f for f in os.listdir(folder_path.get()) if f.lower().endswith(('.png', '.jpg', '.jpeg', '.gif'))]
        
        # Rename the image files based on formatted names and SKUs
        for i, file in enumerate(image_files):
            if i < len(formatted_texts):
                old_path = os.path.join(folder_path.get(), file)
                new_name = formatted_texts[i] + os.path.splitext(file)[1]  # Keep the original file extension
                new_path = os.path.join(folder_path.get(), new_name)
                os.rename(old_path, new_path)
        
        messagebox.showinfo("Success", "Images renamed successfully!")
    
    except Exception as e:
        messagebox.showerror("Error", f"An error occurred while renaming images: {e}")

def clear_fields():
    name_entry.delete("1.0", tk.END)
    sku_entry.delete("1.0", tk.END)
    output_text.config(state=tk.NORMAL)
    output_text.delete("1.0", tk.END)
    output_text.config(state=tk.DISABLED)
    folder_path.set("")  # Clear folder path

def select_folder():
    folder = filedialog.askdirectory()  # Open folder dialog
    if folder:
        folder_path.set(folder)  # Set the folder path in the entry field

# Create the main window
root = tk.Tk()
root.title("Text Renamer")
root.geometry("500x500")

# Labels and input fields
tk.Label(root, text="Enter Names (one per row):").pack()
name_entry = scrolledtext.ScrolledText(root, width=50, height=5)
name_entry.pack()

tk.Label(root, text="Enter SKUs (one per row):").pack()
sku_entry = scrolledtext.ScrolledText(root, width=50, height=5)
sku_entry.pack()

# Label and button to select folder
tk.Label(root, text="Select Folder (where images are stored):").pack()
folder_path = tk.StringVar()
folder_entry = tk.Entry(root, textvariable=folder_path, width=50)
folder_entry.pack()

tk.Button(root, text="Select Folder", command=select_folder).pack()

# Buttons for actions
tk.Button(root, text="Rename", command=rename_text).pack()
tk.Button(root, text="Clear", command=clear_fields).pack()

# Output field to display formatted names and SKUs
tk.Label(root, text="Output:").pack()
output_text = scrolledtext.ScrolledText(root, width=50, height=5, state=tk.DISABLED)
output_text.pack()

# Start the Tkinter main loop
root.mainloop()
