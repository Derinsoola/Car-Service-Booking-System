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

  service_label = tk.Label(service_window, font=("Times New Roman", 12, "bold", text="Service name:")
  service_label.pack(pady=5)
  service_entry = tk.Entry(service_window, width=30)
  service_entry.pack(pady=5)

  price_label= tk.Label = tk.Label(service_window, font=("Times New Roman", 12, "bold"), text='Price:")
  price_label.pack(pady=5)
  price_entry = tk.Entry(service_window, width=30)
  price_entry.pack(pady=5)


  button_frame = tk.Frame(service_window)
  button_frame.pack(pady=20)

def add_service():
  name = service_entry.get()
  price = price_entry.get()

  if not name.strip():
    messagebox.showwarnning("Please enter a service name.")
      return
  if not price.strip():
    messagebox.showwarning("Please enter a price.")
      return
  save_service(name, price)
  messagebox.showinfo("Service Saved.")
  refresh_services()
  service_entry.delete(0, tk.END)
  price_entry.delete(0, tk.END)
  add_service_button = tk.Button(service_window, text="Add Service", command= add_service)
  add_service_button.pack(pady=5)

  service_data = ttk.Treeview(service_window, columns= "ID","Name", "Price"), show=headings")
  service.data.heading("ID", text="Service ID")
  service.data.heading("Name", text="Service Name")
  service.data.heading("Price", text="Price")
  service.data.column("ID", width=100, anchor="center")
  service.data.column("Name", width=250, anchor="center")
  service.data.column("Price", width=250, anchor="center")
  service.data.pack(pady=10)


def refresh_Services():
  item = service_data.get_children()
  for i in item:
    service_data.insert("", "end", values=Service)
  refresh_services()
