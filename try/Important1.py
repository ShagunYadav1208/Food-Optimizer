import customtkinter as ctk

# Sample data to populate the dropdown menu
data = ['Apple', 'Banana', 'Cherry', 'Date', 'Fig', 'Grape', 'Honeydew']

def update_dropdown(*args):
    # Get the search query from the search bar
    query = search_var.get()
    # Filter the data based on the search query
    filtered_data = [item for item in data if query.lower() in item.lower()]
    # Update the dropdown menu with the filtered data
    if filtered_data:
        dropdown_menu.configure(values=filtered_data)
        dropdown_var.set(filtered_data[0])  # Set to first matching item
    else:
        dropdown_menu.configure(values=["No matches found"])
        dropdown_var.set("")

# Create the main application window
app = ctk.CTk()
app.geometry("400x300")
app.title("Custom Tkinter Search with Dropdown Example")

# StringVar to hold the search bar input
search_var = ctk.StringVar()
search_var.trace_add("write", update_dropdown)

# Search bar and dropdown menu combined (Entry widget)
search_entry = ctk.CTkEntry(app, textvariable=search_var)
search_entry.pack(pady=10, padx=10, fill=ctk.X)

# StringVar to hold the selected value from the dropdown menu
dropdown_var = ctk.StringVar()

# Dropdown menu (OptionMenu widget)
dropdown_menu = ctk.CTkOptionMenu(app, variable=dropdown_var, values=data)
dropdown_menu.pack(pady=10)

# Start the main loop of the application
app.mainloop()