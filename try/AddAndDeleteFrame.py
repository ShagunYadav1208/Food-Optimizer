import customtkinter as ctk
from tkinter import messagebox

class Application:
    def __init__(self, master):
        self.master = master
        self.frames = []

        # Add buttons to add and delete frames
        add_button = ctk.CTkButton(master, text="Add Frame", command=self.add_frame)
        add_button.grid(row=0, column=1, padx=10, pady=10)

        delete_button = ctk.CTkButton(master, text="Delete Frame", command=lambda: self.delete_frame(int(self.entry.get()) - 1))
        delete_button.grid(row=1, column=1, padx=10, pady=10)

        delete_all_button = ctk.CTkButton(master, text="Delete All Frames", command=self.delete_all_frames)
        delete_all_button.grid(row=2, column=1, padx=10, pady=10)

        # Entry to get the frame ID to be deleted
        self.entry = ctk.CTkEntry(master, placeholder_text="Enter frame ID")
        self.entry.grid(row=3, column=1, padx=10, pady=10)

    # Method to add a frame
    def add_frame(self):
        frame = ctk.CTkFrame(self.master, width=200, height=100, corner_radius=10)
        frame.grid(row=len(self.frames), column=0, padx=10, pady=10)
        label = ctk.CTkLabel(frame, text=f"Frame {len(self.frames) + 1}")
        label.pack(pady=10)
        self.frames.append(frame)

    # Method to delete a frame
    def delete_frame(self, frame_id):
        if 0 <= frame_id < len(self.frames):
            self.frames[frame_id].destroy()
            self.frames.pop(frame_id)
            self.update_frames_position()
        else:
            messagebox.showerror("Error", f"No frame with ID {frame_id + 1}")

    # Method to update frames' positions after a deletion
    def update_frames_position(self):
        for index, frame in enumerate(self.frames):
            frame.grid(row=index, column=0, padx=10, pady=10)

    # Method to delete all frames
    def delete_all_frames(self):
        for frame in self.frames:
            frame.destroy()
        self.frames.clear()

# Create the main application window
if __name__ == "__main__":
    root = ctk.CTk()
    app = Application(root)
    root.mainloop()
