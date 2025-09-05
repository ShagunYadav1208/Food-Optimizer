import customtkinter as ctk

# Create a custom class for frames with delete functionality
class DeletableFrame(ctk.CTkFrame):
    def __init__(self, parent, name, *args, **kwargs):
        super().__init__(parent, *args, **kwargs)
        self.name = name
        
        self.label = ctk.CTkLabel(self, text=name)
        self.label.pack(side="left", padx=10, pady=5)
        
        self.delete_button = ctk.CTkButton(self, text="Delete", command=self.delete)
        self.delete_button.pack(side="right", padx=10, pady=5)
    
    def delete(self):
        print(f"Deleting frame: {self.name}")
        self.destroy()

# Create main application window
class App(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("Frame Deletion Example")
        self.geometry("400x400")
        
        self.frames = []
        
        self.add_button = ctk.CTkButton(self, text="Add Frame", command=self.add_frame)
        self.add_button.pack(pady=10)
        
        self.frame_container = ctk.CTkFrame(self)
        self.frame_container.pack(fill="both", expand=True, pady=10)
        
    def add_frame(self):
        frame_name = f"Frame {len(self.frames) + 1}"
        frame = DeletableFrame(self.frame_container, frame_name, border_width=1)
        frame.pack(fill="x", pady=5, padx=10)
        self.frames.append(frame)

if __name__ == "__main__":
    app = App()
    app.mainloop()