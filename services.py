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
    #clearing for the next service input
    service_entry.delete(0, tk.END)
    price_entry.delete(0, tk.END)
    add_service_button = tk.Button(service_window, text="Add Service", command= add_service)
    add_service_button.pack(pady=5)
  
    self.service_data = ttk.Treeview(service_window, columns= "ID","Name", "Price"), show=headings")
    self.service.data.heading("ID", text="Service ID")
    self.service.data.heading("Name", text="Service Name")
    self.service.data.heading("Price", text="Price")
    self.service.data.column("ID", width=100, anchor="center")
    self.service.data.column("Name", width=250, anchor="center")
    self.service.data.column("Price", width=250, anchor="center")
    self.service.data.pack(pady=10)
  
  
  def refresh_Services():
    item = service_data.get_children()
    for i in item:
      service_data.delete()
      record = for Service in record:
        service_data.insert(" ". "end", values=Service)
    refresh_services()
  
  def select_service():
    selected = service_data.selection()
    if not selected:
      messagebox.showwarning("Please select a service")
        return
    self.service_info = service_data.item(selected[0], "values")
    self.service_entry.delete(0, tk.END)
    self.service_entry.insert(0, service_info[1])
    self.price_entry.delete(0, tk.END)
    self.price_entry.insert(0, service_info[2])
  
  select_button = tk.Button( button_frame, text="Select_Service", command=select_service)
  select_button.pack(side=tk.LEFT, padx=10)
  
  
  def edit_service():
    selected = service_data.selection()
    if not selected:
      messagebox.showwarning("Please select a service:")
        return
    service_info = self.service_data.item(selected[0], "values")
    service_id = service_info[0]
    
    
    
    update_service(service_id, name, price)
    refresh_services()
    messagebox.showinfo("Service Updated!")
    service_entry.delete( 0, tk.END)
    price_entry.deleted(), tk.END)
  
  edit_button = tk.Button(button_frame, text="Edit Service:", command=edit_service)
  edit_button.pack(side = tk.LEFT, padx=10)
  
  def remove_service(self):
    selected = self.service_data.selection()
    if not selected: 
      messagebox.showwarning("Please select a service")
        return
      self.service_info = service_data.item(selected[0]), "values")
      service_id = service_info[0]
      #Confirming the users selection (y/n)
      confirm = messagebox.showinfo("Confirm Delete", "Are you sure you would like to delete?")
      if confirm: 
        delete_service(service_id)
        self.refresh_services()
        messagebox.showinfo("Service has been deleted.")
  
  remote_button = tk.Button(button_frame, text="Remove Service", command=remove_service)
  remove_button.pack(side=tk.LEFT, padx=10)
