import tkinter as tk
from tkinter import messagebox, ttk
from datetime import datetime
from database import get_all_customers, get_all_services
from database import save_appointment, get_all_appointments, update_appointment, delete_appointment

class AppointmentWindow:
  def __init__(self, parent):
    self.window = tk.Toplevel(parent)
    self.window.title("Appointment Management")
    self.window.geometry('800x600')
    #craeting customer dropdown
    tk.Label(self.window, text="Customer:").pack(pady=5)
    self.customer_list = []
    for customer in get_all_customers():
      
    self.customer_list.append(str(customer[0]) + ", " + customer[1])
    self.customer_box = ttk.Combobox(self.window, values=self.customer_list, state="readonly")
    self.customer_box.pack()
      #creating service dropdown
    tk.Label(self.window, text="Service:").pack(pady=5)
    self.service_list = []
    for service in get_all_services():
        self.service_list.append(str(service[0]) + ", " + service[1])
    self.service_box = ttk.Combobox(self.window, values=self.service_list, state="readonly")
    self.service_box.pack()
    tk.Label(self.window, text="Date (YYYY-MM-DD):").pack(pady=5)
    self.date_entry = tk.Entry(self.window)
    self.date_entry.pack()
  #adding function buttons for appointments
    self.button_frame = tk.Frame(self.window)
    self.button_frame.pack(pady=20)
    tk.Button(self.window, text="Add Appointment", command=self.add_appointment).pack()
    tk.Button(self.button_frame, text="Edit Appointment", command=self.edit_appointment).pack(side=tk.LEFT, padx=10)
    tk.Button(self.button_frame, text="Remove Appointment", command=self.remove_appointment).pack(side=tk.LEFT, padx=10)

    columns = ("ID" , "Customer", "Service", "Date)
    self.table = ttk.Treeview(self.window, columns=columns, show="headings")
    for column in columns:
        self.table.heading(column, text=column)
        self.table.column(column, width=150, anchor="center")
    self.table.pack(pady=10)
    self.refresh_appointments()
    
    def check_form(self):
        if not self.customer_box.get() or not self.service_box.get():
            messagebox.showwarning("Please choose a customer and a service.")
            return False
        #rasing error if entered date is wrong
        try:
            datetime.strptime(self.date_entry.get(), "%Y-%m-%d")
        except ValueError:
            messagebox.showwarning("Date must be in YYYY-MM-DD.")
            return False
        return True

    def add_appointment(self):
        if not self.check_form():
            return
        customer_id = self.customer_box.get().split(", ")[0]
        service_id = self.service_box.get().split(", ")[0]
        save_appointment(customer_id, service_id, self.date_entry.get())
        messagebox.showinfo("Successful!", "Appointment saved")

  def edit_appointment(self):
    selected = self.table.selection()
    if not selected:
      messagebox.showwarning("Please select an appointment.")
        return
    if not self.check_form():
      return
    appointment_id = self.table.item(selected[0], "values")[0]
    customer_id = self.customer.box.get().split(", ")[0]
    service_id = self.service.box.get().split(", ")[0]
    update_appointment(appointment_id, customer_id, service_id, self.date_entry.get())
    self.refresh_appointments()

  def remove_appointments(self):
    selected = self.table.selection()
    if not selected:
      messagebox.showwarning("Please select an appointment.")
        return
    if messagebox.askyesno("Delete your appointment?"):

    delete_appointment(self.table.item(selected[0], "values")[0]
    self.refresh_appointments()


  def refresh_appointments(self):
      for row in self.table.get_children():
        self.table.delete(row)
        self.table.insert("", "end", values=appointment)
