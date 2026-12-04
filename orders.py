import tkinter as tk
from tkinter import messagebox, ttk
from database import save_service, get_Services, update_service, delete_service

def open_service_window(parent): 
  service_window = tk.Toplevel(parent)
  service_window.title("Service Management")
  service_window.geometry('800x600')

  label = tk. Label(service_window, font=("Times New Roman", 18, "bold"), 
          text="Service Management System")
  label.pack(pady=20)
