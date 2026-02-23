import pytesseract
import cv2
from PIL import Image, ImageTk
import tkinter as tk
from tkinter import filedialog, messagebox, ttk, scrolledtext
import os
import pyperclip

pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

def preprocess_image(image_path):
    img = cv2.imread(image_path)
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    _, thresh = cv2.threshold(gray, 150, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
    return thresh

def extract_text(image_path):
    preprocessed = preprocess_image(image_path)
    pil_img = Image.fromarray(preprocessed)
    text = pytesseract.image_to_string(pil_img)
    return text

def save_text(text, output_path="output.txt"):
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write(text)

def browse_file():
    file_path = filedialog.askopenfilename(
        title="Select Handwritten Image",
        filetypes=[("Image Files", "*.jpg *.jpeg *.png *.bmp")]
    )
    if file_path:
        entry_var.set(file_path)
        show_image(file_path)

def show_image(path):
    try:
        pil_image = Image.open(path)
        pil_image.thumbnail((250, 250))
        tk_image = ImageTk.PhotoImage(pil_image)
        image_label.config(image=tk_image)
        image_label.image = tk_image
    except Exception:
        image_label.config(image='')
        image_label.image = None

def run_ocr():
    image_path = entry_var.get()
    if not image_path or not os.path.exists(image_path):
        messagebox.showerror("Error", "Please select a valid image file.")
        return
    try:
        text = extract_text(image_path)
        save_text(text)
        text_box.delete(1.0, tk.END)
        text_box.insert(tk.END, text)
        messagebox.showinfo("Success", "Text extracted and saved to output.txt")
    except Exception as e:
        messagebox.showerror("Error", str(e))

def copy_text():
    content = text_box.get(1.0, tk.END).strip()
    if content:
        pyperclip.copy(content)
        messagebox.showinfo("Copied", "Text copied to clipboard!")

def clear_all():
    entry_var.set('')
    text_box.delete(1.0, tk.END)
    image_label.config(image='')
    image_label.image = None

root = tk.Tk()
root.title("📝 Handwriting to Text Converter")
root.geometry("800x600")
root.resizable(False, False)
root.configure(bg="#121212")  # dark background

style = ttk.Style(root)
style.theme_use('clam')

# Custom colors
bg_color = "#121212"
fg_color = "#E0E0E0"
button_bg = "#1F6FEB"
button_fg = "#FFFFFF"
entry_bg = "#1E1E1E"
entry_fg = "#FFFFFF"
text_bg = "#1E1E1E"
text_fg = "#FFFFFF"

style.configure('TFrame', background=bg_color)
style.configure('TLabel', background=bg_color, foreground=fg_color, font=('Segoe UI', 11))
style.configure('TButton', background=button_bg, foreground=button_fg, font=('Segoe UI', 10, 'bold'), padding=6)
style.map('TButton',
          background=[('active', '#145DBF')],
          foreground=[('active', '#FFFFFF')])

entry_var = tk.StringVar()

top_frame = ttk.Frame(root, padding=10)
top_frame.pack(fill=tk.X)

ttk.Label(top_frame, text="Select an image:").pack(anchor='w')

entry = tk.Entry(top_frame, textvariable=entry_var, width=70,
                 bg=entry_bg, fg=entry_fg, insertbackground=fg_color,
                 relief=tk.FLAT, font=('Segoe UI', 11))
entry.pack(side=tk.LEFT, padx=(0, 10))

browse_btn = ttk.Button(top_frame, text="Browse", command=browse_file)
browse_btn.pack(side=tk.LEFT)

image_frame = ttk.Frame(root, padding=10)
image_frame.pack()
image_label = ttk.Label(image_frame)
image_label.pack()

button_frame = ttk.Frame(root, padding=10)
button_frame.pack()

extract_btn = ttk.Button(button_frame, text="Extract Text", command=run_ocr)
extract_btn.pack(side=tk.LEFT, padx=5)

copy_btn = ttk.Button(button_frame, text="Copy to Clipboard", command=copy_text)
copy_btn.pack(side=tk.LEFT, padx=5)

clear_btn = ttk.Button(button_frame, text="Clear", command=clear_all)
clear_btn.pack(side=tk.LEFT, padx=5)

text_frame = ttk.Frame(root, padding=10)
text_frame.pack(fill=tk.BOTH, expand=True)

ttk.Label(text_frame, text="Extracted Text:").pack(anchor='w')
text_box = scrolledtext.ScrolledText(text_frame, wrap=tk.WORD, width=90, height=20,
                                     background=text_bg, foreground=text_fg, insertbackground=fg_color)
text_box.pack(fill=tk.BOTH, expand=True)

root.mainloop()
