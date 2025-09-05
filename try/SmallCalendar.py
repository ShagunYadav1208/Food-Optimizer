import customtkinter as ctk
from tkcalendar import DateEntry

# Function to get the selected date
def get_selected_date():
    selected_date = date_entry.get()
    print(f"Selected date: {selected_date}")

# Create the main application window
app = ctk.CTk()
app.geometry("400x300")
app.title("Custom Tkinter Date Picker Example")

# Label for the date picker
label = ctk.CTkLabel(app, text="Select a date:")
label.pack(pady=10)

# DateEntry widget from tkcalendar
date_entry = DateEntry(app, date_pattern='dd-mm-y')
date_entry.pack(pady=10)

# Button to print the selected date
select_button = ctk.CTkButton(app, text="Get Date", command=get_selected_date)
select_button.pack(pady=10)

# Start the main loop of the application
app.mainloop()