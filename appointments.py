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
  self.customer_list.append(str(customer[0]) + " - " + customer[1])
    self.customer_box = ttk.Combobox(self.window, values=self.customer_list, state="readonly")
    self.customer_box.pack()
      #creating service dropdown
    tk.Label(self.window, text="Service:").pack(pady=5)
    self.service_list = []
    for service in get_all_services():
        self.service_list.append(str(service[0]) + " - " + service[1])
    self.service_box = ttk.Combobox(self.window, values=self.service_list, state="readonly")
    self.service_box.pack()
    tk.Label(self.window, text="Date (YYYY-MM-DD):").pack(pady=5)
    self.date_entry = tk.Entry(self.window)
    self.date_entry.pack()

    self.button_frame = tk.Frame(self.window)
    self.button_frame.pack(pady=20)
