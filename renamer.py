import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import os
import shutil
import re
from pathlib import Path

class ImageNameAppenderGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Image Name Appender")
        self.root.geometry("700x650")
        self.root.resizable(True, True)
        
        # Store selected files
        self.selected_files = []
        
        # Create main frame
        main_frame = ttk.Frame(root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Configure grid weights
        root.columnconfigure(0, weight=1)
        root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=1)
        
        # File selection section
        file_frame = ttk.LabelFrame(main_frame, text="Select Images", padding="10")
        file_frame.grid(row=0, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=(0, 10))
        file_frame.columnconfigure(1, weight=1)
        
        ttk.Button(file_frame, text="Browse Images", command=self.browse_files).grid(row=0, column=0, padx=(0, 10))
        ttk.Button(file_frame, text="Add More Images", command=self.add_more_files).grid(row=0, column=1, padx=(0, 10))
        ttk.Button(file_frame, text="Clear Selection", command=self.clear_selection).grid(row=0, column=2)
        
        # Selected files display
        ttk.Label(main_frame, text="Selected Images:").grid(row=1, column=0, sticky=tk.W, pady=(0, 5))
        
        # Create frame for listbox and scrollbar
        listbox_frame = ttk.Frame(main_frame)
        listbox_frame.grid(row=2, column=0, columnspan=3, sticky=(tk.W, tk.E, tk.N, tk.S), pady=(0, 10))
        listbox_frame.columnconfigure(0, weight=1)
        listbox_frame.rowconfigure(0, weight=1)
        
        self.files_listbox = tk.Listbox(listbox_frame, height=8)
        self.files_listbox.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        files_scrollbar = ttk.Scrollbar(listbox_frame, orient="vertical", command=self.files_listbox.yview)
        files_scrollbar.grid(row=0, column=1, sticky=(tk.N, tk.S))
        self.files_listbox.configure(yscrollcommand=files_scrollbar.set)
        
        # Name input section
        name_frame = ttk.LabelFrame(main_frame, text="Naming Options", padding="10")
        name_frame.grid(row=3, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=(0, 10))
        name_frame.columnconfigure(1, weight=1)
        
        ttk.Label(name_frame, text="Name to add after '-':").grid(row=0, column=0, sticky=tk.W, pady=(0, 5))
        self.name_entry = ttk.Entry(name_frame, width=30)
        self.name_entry.grid(row=1, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=(0, 10))
        
        # Remove suffixes option
        self.remove_suffixes = tk.BooleanVar(value=True)
        ttk.Checkbutton(name_frame, text="Remove suffixes like '-scaled', '-copy', '-1', etc.", 
                       variable=self.remove_suffixes).grid(row=2, column=0, columnspan=2, sticky=tk.W, pady=(0, 5))
        
        # Naming pattern options
        self.naming_pattern = tk.StringVar(value="append")
        ttk.Radiobutton(name_frame, text="Add after existing '-' (e.g., Name-Existing-NewName)", 
                       variable=self.naming_pattern, value="append").grid(row=3, column=0, columnspan=2, sticky=tk.W)
        ttk.Radiobutton(name_frame, text="Replace everything after first '-' (e.g., Name-NewName)", 
                       variable=self.naming_pattern, value="replace").grid(row=4, column=0, columnspan=2, sticky=tk.W)
        ttk.Radiobutton(name_frame, text="Replace last segment (e.g., Name-Existing-NewName)", 
                       variable=self.naming_pattern, value="replace_last").grid(row=5, column=0, columnspan=2, sticky=tk.W)
        ttk.Radiobutton(name_frame, text="Add '-NewName' if no dash exists", 
                       variable=self.naming_pattern, value="add_dash").grid(row=6, column=0, columnspan=2, sticky=tk.W)
        
        # Output options
        output_frame = ttk.LabelFrame(main_frame, text="Output Options", padding="10")
        output_frame.grid(row=4, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=(0, 10))
        output_frame.columnconfigure(1, weight=1)
        
        self.output_option = tk.StringVar(value="same_folder")
        ttk.Radiobutton(output_frame, text="Rename original files", 
                       variable=self.output_option, value="rename_original").grid(row=0, column=0, sticky=tk.W)
        ttk.Radiobutton(output_frame, text="Copy to same folder with new names", 
                       variable=self.output_option, value="same_folder").grid(row=0, column=1, sticky=tk.W)
        
        ttk.Radiobutton(output_frame, text="Copy to custom folder:", 
                       variable=self.output_option, value="custom_folder").grid(row=1, column=0, sticky=tk.W)
        
        folder_frame = ttk.Frame(output_frame)
        folder_frame.grid(row=2, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=(5, 0))
        folder_frame.columnconfigure(0, weight=1)
        
        self.output_folder = tk.StringVar()
        self.folder_entry = ttk.Entry(folder_frame, textvariable=self.output_folder)
        self.folder_entry.grid(row=0, column=0, sticky=(tk.W, tk.E), padx=(0, 10))
        ttk.Button(folder_frame, text="Browse", command=self.browse_output_folder).grid(row=0, column=1)
        
        # Process button
        self.process_btn = ttk.Button(main_frame, text="Process Images", command=self.process_images)
        self.process_btn.grid(row=5, column=0, columnspan=3, pady=(10, 10))
        
        # Progress bar
        self.progress = ttk.Progressbar(main_frame, mode='determinate')
        self.progress.grid(row=6, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=(0, 10))
        
        # Status label
        self.status_label = ttk.Label(main_frame, text="Ready to select images...")
        self.status_label.grid(row=7, column=0, columnspan=3, sticky=tk.W)
        
        # Configure grid weights
        main_frame.rowconfigure(2, weight=1)
        
        # Bind Enter key to process
        self.name_entry.bind('<Return>', lambda event: self.process_images())
        
    def browse_files(self):
        filetypes = [
            ("Image files", "*.jpg *.jpeg *.png *.gif *.bmp *.tiff *.webp"),
            ("JPEG files", "*.jpg *.jpeg"),
            ("PNG files", "*.png"),
            ("All files", "*.*")
        ]
        
        files = filedialog.askopenfilenames(
            title="Select Image Files",
            filetypes=filetypes
        )
        
        if files:
            self.selected_files = list(files)
            self.update_files_display()
    
    def add_more_files(self):
        filetypes = [
            ("Image files", "*.jpg *.jpeg *.png *.gif *.bmp *.tiff *.webp"),
            ("JPEG files", "*.jpg *.jpeg"),
            ("PNG files", "*.png"),
            ("All files", "*.*")
        ]
        
        files = filedialog.askopenfilenames(
            title="Select Additional Image Files",
            filetypes=filetypes
        )
        
        if files:
            for file in files:
                if file not in self.selected_files:
                    self.selected_files.append(file)
            self.update_files_display()
    
    def clear_selection(self):
        self.selected_files = []
        self.update_files_display()
    
    def update_files_display(self):
        self.files_listbox.delete(0, tk.END)
        for file_path in self.selected_files:
            filename = os.path.basename(file_path)
            self.files_listbox.insert(tk.END, filename)
        
        count = len(self.selected_files)
        self.status_label.config(text=f"Selected {count} image(s)")
    
    def browse_output_folder(self):
        folder = filedialog.askdirectory(title="Select Output Folder")
        if folder:
            self.output_folder.set(folder)
    
    def remove_common_suffixes(self, filename):
        """Remove common suffixes like -scaled, -copy, -1, etc."""
        # Common suffixes to remove (case insensitive)
        suffix_patterns = [
            r'-scaled$',
            r'-copy$',
            r'-Copy$',
            r'-\d+$',
            r'-\(\d+\)$',
            r'-thumbnail$',
            r'-thumb$',
            r'-small$',
            r'-medium$',
            r'-large$',
            r'-resized$',
            r'-compressed$',
            r'-edited$',
            r'-final$',
            r'-new$',
            r'-temp$',
            r'-backup$'
        ]
        
        cleaned_filename = filename
        for pattern in suffix_patterns:
            cleaned_filename = re.sub(pattern, '', cleaned_filename, flags=re.IGNORECASE)
        
        return cleaned_filename
    
    def generate_new_filename(self, original_path, name_to_add):
        path_obj = Path(original_path)
        filename = path_obj.stem  # filename without extension
        extension = path_obj.suffix
        
        # Clean up filename - remove double dashes and extra spaces
        filename = re.sub(r'-+', '-', filename)  # Replace multiple dashes with single dash
        filename = filename.strip('-')  # Remove leading/trailing dashes
        
        # Remove suffixes if option is enabled
        if self.remove_suffixes.get():
            filename = self.remove_common_suffixes(filename)
        
        # Clean up the name_to_add - replace spaces with dashes and remove extra dashes
        clean_name = name_to_add.replace(' ', '-')
        clean_name = re.sub(r'-+', '-', clean_name)  # Replace multiple dashes with single dash
        clean_name = clean_name.strip('-')  # Remove leading/trailing dashes
        
        # Get the selected naming pattern
        pattern = self.naming_pattern.get()
        
        if pattern == "append":
            # Add after existing dash: Home-Security-Companies -> Home-Security-Companies-Bantam-CT
            if '-' in filename:
                new_filename = filename + '-' + clean_name
            else:
                # If no dash exists, add one
                new_filename = filename + '-' + clean_name
                
        elif pattern == "replace":
            # Replace everything after first dash: Home-Security-Companies -> Home-Bantam-CT
            if '-' in filename:
                base_name = filename.split('-')[0]
                new_filename = base_name + '-' + clean_name
            else:
                new_filename = filename + '-' + clean_name
                
        elif pattern == "replace_last":
            # Replace the last segment: Security-Cameras-Installation-Griswold-CT -> Security-Cameras-Installation-Grosvenor-Dale-CT
            if '-' in filename:
                parts = filename.split('-')
                if len(parts) > 1:
                    # For location names like "Griswold-CT", we want to replace potentially multiple segments
                    # Check if the last few segments might be a location (contains state abbreviation)
                    state_abbrevs = ['AL', 'AK', 'AZ', 'AR', 'CA', 'CO', 'CT', 'DE', 'FL', 'GA', 'HI', 'ID', 'IL', 'IN', 'IA', 'KS', 'KY', 'LA', 'ME', 'MD', 'MA', 'MI', 'MN', 'MS', 'MO', 'MT', 'NE', 'NV', 'NH', 'NJ', 'NM', 'NY', 'NC', 'ND', 'OH', 'OK', 'OR', 'PA', 'RI', 'SC', 'SD', 'TN', 'TX', 'UT', 'VT', 'VA', 'WA', 'WV', 'WI', 'WY']
                    
                    # Find where the location might start by looking for state abbreviations
                    location_start_index = len(parts) - 1  # Default to last segment
                    
                    for i in range(len(parts) - 1, -1, -1):
                        if parts[i].upper() in state_abbrevs:
                            # Found a state abbreviation, the location likely starts before this
                            if i > 0:  # Make sure there's at least one part before the state
                                location_start_index = i - 1
                            break
                    
                    # Replace from the location start to the end
                    new_parts = parts[:location_start_index] + clean_name.split('-')
                    new_filename = '-'.join(new_parts)
                else:
                    # Only one part, add the new name
                    new_filename = filename + '-' + clean_name
            else:
                # No dash exists, add one with the new name
                new_filename = filename + '-' + clean_name
                
        elif pattern == "add_dash":
            # Only add dash and name if no dash exists
            if '-' in filename:
                new_filename = filename  # Keep as is if dash already exists
            else:
                new_filename = filename + '-' + clean_name
        
        # Final cleanup - ensure no double dashes
        new_filename = re.sub(r'-+', '-', new_filename)
        new_filename = new_filename.strip('-')
        
        return new_filename + extension
    
    def process_images(self):
        if not self.selected_files:
            messagebox.showwarning("No Files", "Please select some image files first.")
            return
        
        name_to_add = self.name_entry.get().strip()
        if not name_to_add:
            messagebox.showwarning("No Name", "Please enter a name to add.")
            return
        
        output_option = self.output_option.get()
        
        if output_option == "custom_folder" and not self.output_folder.get():
            messagebox.showwarning("No Output Folder", "Please select an output folder.")
            return
        
        # Setup progress bar
        self.progress['maximum'] = len(self.selected_files)
        self.progress['value'] = 0
        
        processed_count = 0
        error_count = 0
        
        for i, file_path in enumerate(self.selected_files):
            try:
                new_filename = self.generate_new_filename(file_path, name_to_add)
                
                if output_option == "rename_original":
                    # Rename the original file
                    new_path = os.path.join(os.path.dirname(file_path), new_filename)
                    if new_path != file_path:  # Only rename if name actually changed
                        os.rename(file_path, new_path)
                    
                elif output_option == "same_folder":
                    # Copy to same folder with new name
                    new_path = os.path.join(os.path.dirname(file_path), new_filename)
                    if new_path != file_path:  # Only copy if name changed
                        shutil.copy2(file_path, new_path)
                    
                elif output_option == "custom_folder":
                    # Copy to custom folder
                    output_dir = self.output_folder.get()
                    os.makedirs(output_dir, exist_ok=True)
                    new_path = os.path.join(output_dir, new_filename)
                    shutil.copy2(file_path, new_path)
                
                processed_count += 1
                
            except Exception as e:
                error_count += 1
                print(f"Error processing {file_path}: {str(e)}")
            
            # Update progress
            self.progress['value'] = i + 1
            self.status_label.config(text=f"Processing... {i + 1}/{len(self.selected_files)}")
            self.root.update_idletasks()
        
        # Show completion message
        if error_count == 0:
            message = f"Successfully processed {processed_count} images!"
        else:
            message = f"Processed {processed_count} images with {error_count} errors."
        
        messagebox.showinfo("Processing Complete", message)
        self.status_label.config(text=f"Complete: {processed_count} processed, {error_count} errors")

def main():
    root = tk.Tk()
    app = ImageNameAppenderGUI(root)
    root.mainloop()

if __name__ == "__main__":
    main()