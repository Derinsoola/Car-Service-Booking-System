import tkinter as tk
from tkinter import messagebox, ttk
from database import save_service, get_Services, update_service, delete_service


class ServiceWindow
  def __init__(self, parent): 
    self.service_window = tk.Toplevel(parent)
    self.service_window.title("Service Management")
    self.service_window.geometry('800x600')
    label = tk. Label(self.service_window, font=("Times New Roman", 18, "bold"), text="Service Management System")
    label.pack(pady=20)
   #User input for service form
    self.service_label = tk.Label(self.service_window, font=("Times New Roman", 12, "bold", text="Service name:")
    self. service_label.pack(pady=5)
    self.service_entry = tk.Entry(self.service_window, width=30)
    self.service_entry.pack(pady=5)
  
    price_label= tk.Label = tk.Label(self.service_window, font=("Times New Roman", 12, "bold"), text='Price:")
    price_label.pack(pady=5)
    self.price_entry = tk.Entry(self.service_window, width=30)
    self.price_entry.pack(pady=5)
    
    button_frame = tk.Frame(self.service_window)
    button_frame.pack(pady=20)
    
    self.service_data = ttk.Treeview(service_window, columns=("ID","Name", "Price"), show="headings", height=8)
    self.service.data.heading("ID", text="Service ID")
    self.service.data.heading("Name", text="Service Name")
    self.service.data.heading("Price", text="Price")
    self.service.data.column("ID", width=100, anchor="center")
    self.service.data.column("Name", width=250, anchor="center")
    self.service.data.column("Price", width=250, anchor="center")
    self.service.data.pack(pady=10)

    select_button = tk.Button(button_frame, text="Select Service", command=self.select_service)
    select_button.pack(side=tk.LEFT, padx=10)
    edit_button = tk.Button(button_frame, text="Edit Service", command=self.edit_service)
    edit_button.pack(side=tk.LEFT, padx=10)
    remove_button = tk.Button(button_frame, text="Remove Service", command=self.remove_service)
    remove_button.pack(side=tk.LEFT, padx=10)
    self.refresh_services()

  def check_form(self):
    name = self.service_name_entry.get()
    price = self.price_entry.get()
    if not name.strip():
      messagebox.showwarning("Warning", "Please enter service name.")
        return False
    if not price.strip():
      messagebox.showwarning("Warning", "Please enter price.")
        return False
    try:
        number = float(price)
    except ValueError:
        number = -1
    if not 0 <= number < float("inf"):
      messagebox.showwarning("Warning", "Price must be a positive number.")
        return False
      return True

  def clear_form(self):
    self.service_name_entry.delete(0, tk.END)
    self.price_entry.delete(0, tk.END)

 
  def add_service(self):
    if not self.check_form():
      return
    save_service(self.service_name_entry.get(), float(self.price_entry.get()))
    messagebox.showinfo("Service Saved.")
    self.refresh_services()
    self.clear_form()
  
  def refresh_Services(self):
    item = service_data.get_children()
    for i in item:
      self.service_data.delete(i)
    record = get_services()
    for Service in record:
      self.service_data.insert("", "end", values=Service)
  
  def select_service(self):
    selected = service_data.selection()
    if not selected:
      messagebox.showwarning("Please select a service")
        return
    service_info = self.service_data.item(selected[0], "values")
    self.clear_form()
    self.service_entry.insert(0, service_info[1])
    self.price_entry.insert(0, service_info[2])
  
  def edit_service(self):
    selected = service_data.selection()
    if not selected:
      messagebox.showwarning("Please select a service:")
        return
    if not self.check_form():
        return
    service_info = self.service_data.item(selected[0], "values")
    service_id = service_info[0]
    update_service(service_id, self.service_name_entry.get(), float(self.price_entry.get()))
    self.refresh_services()
    messagebox.showinfo("Service Updated!")
    self.clear_form()
  
  def remove_service(self):
    selected = self.service_data.selection()
    if not selected: 
      messagebox.showwarning("Please select a service")
        return
    self.service_info = service_data.item(selected[0]), "values")
    service_id = service_info[0] 
    confirm = messagebox.showinfo("Confirm Delete", "Are you sure you would like to delete?")
    if confirm: 
      delete_service(service_id)
      self.refresh_services()
      messagebox.showinfo("Service has been deleted.")
