import tkinter as tk
from tkinter import filedialog, messagebox
from PIL import Image, ImageTk
import cv2
import numpy as np
import os


def detect_watermark(image):
    """
    Detect the watermark position in the image using adaptive thresholding and contours.

    Args:
        image (numpy.ndarray): Input image.

    Returns:
        numpy.ndarray: Binary mask for the watermark area.
    """
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    
    # Adaptive thresholding for better text/watermark isolation
    thresh = cv2.adaptiveThreshold(gray, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C, 
                                   cv2.THRESH_BINARY_INV, 11, 2)
    
    # Perform morphological operations to enhance watermark detection
    kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (3, 3))
    morphed = cv2.morphologyEx(thresh, cv2.MORPH_CLOSE, kernel, iterations=2)
    
    # Find contours in the processed image
    contours, _ = cv2.findContours(morphed, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    
    mask = np.zeros_like(gray)
    for contour in contours:
        x, y, w, h = cv2.boundingRect(contour)
        if 50 < w < 300 and 20 < h < 100:  # Adjust ranges for watermark size
            cv2.drawContours(mask, [contour], -1, 255, -1)
    
    return mask


def remove_watermark(image, watermark_mask=None):
    """
    Remove watermark from an image using a detected mask.

    Args:
        image (numpy.ndarray): Input image.
        watermark_mask (numpy.ndarray): Binary mask of the watermark area.

    Returns:
        numpy.ndarray: Image with the watermark removed.
    """
    if watermark_mask is None:
        watermark_mask = detect_watermark(image)
        if not np.any(watermark_mask):
            # If no watermark detected, return the original image
            return image
    
    # Use inpainting for accurate watermark removal
    inpainted_image = cv2.inpaint(image, watermark_mask, 3, cv2.INPAINT_TELEA)
    return inpainted_image


def process_images(images, output_folder, resize_width=1920, resize_height=1080):
    """
    Process multiple images to remove watermarks and resize them.

    Args:
        images (list): List of image file paths.
        output_folder (str): Path to save processed images.
        resize_width (int): Width to resize images (default: 1920).
        resize_height (int): Height to resize images (default: 1080).
    """
    if not os.path.exists(output_folder):
        os.makedirs(output_folder)

    for image_path in images:
        try:
            # Load the image
            image = cv2.imread(image_path)
            if image is None:
                raise ValueError(f"Unable to load {image_path}")

            # Remove the watermark
            watermark_mask = detect_watermark(image)
            image_without_watermark = remove_watermark(image, watermark_mask)

            # Resize the image
            resized_image = cv2.resize(image_without_watermark, (resize_width, resize_height), interpolation=cv2.INTER_AREA)

            # Convert to RGB and save as .webp
            resized_image = cv2.cvtColor(resized_image, cv2.COLOR_BGR2RGB)
            pil_image = Image.fromarray(resized_image)

            output_path = os.path.join(output_folder, os.path.splitext(os.path.basename(image_path))[0] + ".webp")
            pil_image.save(output_path, "WEBP")

        except Exception as e:
            messagebox.showerror("Error", f"Failed to process {os.path.basename(image_path)}: {e}")

    messagebox.showinfo("Success", f"Processed {len(images)} images. Saved to {output_folder}.")


def select_images():
    """Open file dialog to select multiple image files."""
    filetypes = [("Image files", "*.jpg *.jpeg *.png"), ("All files", "*.*")]
    files = filedialog.askopenfilenames(title="Select Images", filetypes=filetypes)
    image_list.set("\n".join(files))


def select_output_folder():
    """Open file dialog to select an output folder."""
    folder = filedialog.askdirectory(title="Select Output Folder")
    output_folder_var.set(folder)


def process_selected_images():
    """Process selected images with watermark removal and resizing."""
    images = image_list.get().split("\n")
    output_folder = output_folder_var.get()

    if not images or images == [""]:
        messagebox.showerror("Error", "Please select at least one image.")
        return

    if not output_folder:
        messagebox.showerror("Error", "Please select an output folder.")
        return

    process_images(images, output_folder)


# Create GUI application
root = tk.Tk()
root.title("Watermark Remover & Image Resizer")
root.geometry("500x400")

# Image list
image_list = tk.StringVar()
tk.Label(root, text="Selected Images:").pack(anchor="w", padx=10, pady=5)
tk.Entry(root, textvariable=image_list, width=50).pack(padx=10, pady=5)

tk.Button(root, text="Select Images", command=select_images).pack(pady=5)

# Output folder
output_folder_var = tk.StringVar()
tk.Label(root, text="Output Folder:").pack(anchor="w", padx=10, pady=5)
tk.Entry(root, textvariable=output_folder_var, width=40).pack(padx=10, pady=5, fill="x")
tk.Button(root, text="Select Output Folder", command=select_output_folder).pack(pady=5)

# Process button
tk.Button(root, text="Process Images", command=process_selected_images, bg="green", fg="white").pack(pady=20)

# Run the application
root.mainloop()
