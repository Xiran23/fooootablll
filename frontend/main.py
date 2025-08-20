import tkinter as tk
from tkinter import filedialog, messagebox
import requests
import threading

API_URL_UPLOAD = "http://127.0.0.1:8000/upload"

# Function to check backend reachability
def check_backend():
    try:
        response = requests.post(API_URL_UPLOAD)
        status_label.config(text=f"Backend reachable! Status: {response.status_code}", fg="green")
    except requests.exceptions.ConnectionError:
        status_label.config(text="Backend NOT reachable. Check if it's running.", fg="red")

# Function to upload file
def upload_file():
    file_path = filedialog.askopenfilename(filetypes=[("Video files", "*.mp4 *.avi *.mov")])
    if not file_path:
        return

    status_label.config(text="Uploading file...", fg="blue")

    def do_upload():
        try:
            with open(file_path, 'rb') as f:
                files = {'file': f}
                response = requests.post(API_URL_UPLOAD, files=files)
            if response.status_code == 200:
                status_label.config(text="Upload successful!", fg="green")
            else:
                status_label.config(text=f"Error: {response.status_code} - {response.text}", fg="red")
        except Exception as e:
            status_label.config(text=f"Upload failed: {e}", fg="red")

    threading.Thread(target=do_upload).start()

# Tkinter GUI setup
root = tk.Tk()
root.title("Football Highlights Uploader")
root.geometry("500x300")
root.configure(bg="#1e1e2f")  # Dark background

title_label = tk.Label(root, text="Football Highlights Generator", font=("Arial", 18, "bold"), bg="#1e1e2f", fg="#ffcc00")
title_label.pack(pady=20)

status_label = tk.Label(root, text="Check backend status first.", font=("Arial", 12), bg="#1e1e2f", fg="white")
status_label.pack(pady=10)

check_btn = tk.Button(root, text="Check Backend", command=check_backend, bg="#ffcc00", fg="#1e1e2f", font=("Arial", 12, "bold"))
check_btn.pack(pady=10)

upload_btn = tk.Button(root, text="Upload Video", command=upload_file, bg="#00ccff", fg="#1e1e2f", font=("Arial", 12, "bold"))
upload_btn.pack(pady=10)

root.mainloop()
