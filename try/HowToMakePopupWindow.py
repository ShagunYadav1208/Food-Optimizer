import customtkinter as ctk

def open_popup():
    popup = ctk.CTk()
    popup.geometry("300x200")
    popup.title("Popup Window")

    label = ctk.CTkLabel(popup, text="This is a popup window.")
    label.pack(pady=20)

    close_button = ctk.CTkButton(popup, text="Close", command=popup.destroy)
    close_button.pack(pady=10)

    popup.mainloop()

app = ctk.CTk()
app.geometry("300x200")
app.title("Main Application")

popup_button = ctk.CTkButton(app, text="Open Popup", command=open_popup)
popup_button.pack(pady=20)

app.mainloop()