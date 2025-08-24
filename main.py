import tkinter as tk
from tkinter import filedialog

def open_file():
    file_path = filedialog.askopenfilename(
        title="Select a file",
        filetypes= (
            ('Image files', '*.jpg *.jpeg *.png *.gif *.bmp *.tiff *.webp'),
            ('JPEG files', '*.jpg *.jpeg'),
            ('PNG files', '*.png'),
            ('GIF files', '*.gif'),
            ('BMP files', '*.bmp'),
            ('All files', '*.*')
        )
    )
    if file_path:  # If the user didn’t cancel
        print("Selected file:", file_path)

root = tk.Tk()
root.title("FileDialog Example")

button = tk.Button(root, text="Open File", command=open_file)
button.pack(pady=20)

root.mainloop()
