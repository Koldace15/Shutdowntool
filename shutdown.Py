import os
import tkinter as tk
from tkinter import messagebox
from datetime import datetime

class ShutdownTool:
    def __init__(self, root):
        self.root = root
        self.root.title("Shutdown timer")
        self.root.geometry("320x200")
        self.root.resizable(False, False)

        self.label = tk.Label(root, text = "Enter Delay in seconds:")
        self.label.pack(pady=(15,5))

        self.entry_seconds = tk.Entry(root,width=20)
        self.entry_seconds.pack(pady=5)
        self.entry_seconds.bind("<Return>", self.schedule_shutdown)


        self.btn_schedule = tk.Button(
            root,
            text="Schedule Shutdown",
            command=self.schedule_shutdown
        )
        self.btn_schedule.pack(pady=5)

        self.btn_cancel = tk.Button(
            root,
            text="Cancel Shutdown",
            command=self.cancel_shutdown
        )
        self.btn_cancel.pack(pady=5)

        self.btn_exit = tk.Button(
            root,
            text="Exit",
            command=self.exit_program
        )
        self.btn_exit.pack(pady=5)
    
    def schedule_shutdown(self, event = None):
        input_value = self.entry_seconds.get()

        try:
            now  = datetime.now()
            horas = now.hour
            seconds = int(input_value)
            if seconds<0:
                raise ValueError
            os.system(f"shutdown /s /t {seconds}")
            messagebox.showwarning("Success",f"Shutdown in {seconds} seconds")
            if (horas>7 and horas <12 ):
                messagebox.showinfo("Greetings! ","Good morning")
            elif(horas == 12):
                messagebox.showinfo("Greetings! ","Good noon")
            else:
                messagebox.showinfo("Greetings !","Good night")
            self.root.destroy() 
        except:
            messagebox.showerror("Invalid input","Please enter again")
    
    def cancel_shutdown(self):
        os.system("shutdown /a")
        messagebox.showinfo("Cancelled", "Shutdown cancelled")
    
    def exit_program(self):
        self.root.destroy()

root = tk.Tk()
app = ShutdownTool(root)
root.mainloop()