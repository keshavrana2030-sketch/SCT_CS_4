import tkinter as tk

# Function to record key presses
def key_pressed(event):
    key = event.keysym

    output_label.config(text=f"Last Key Pressed: {key}")

    with open("key_log.txt", "a") as file:
        file.write(key + "\n")


# Main Window
root = tk.Tk()

root.title("Keyboard Event Monitor")

root.geometry("500x250")


title = tk.Label(
    root,
    text="Keyboard Event Monitor",
    font=("Arial", 18, "bold")
)

title.pack(pady=20)


instruction = tk.Label(
    root,
    text="Press any key inside this window",
    font=("Arial", 12)
)

instruction.pack()


output_label = tk.Label(
    root,
    text="Waiting for key press...",
    font=("Arial", 14)
)

output_label.pack(pady=30)


# Detect key press inside this window only
root.bind("<Key>", key_pressed)


root.mainloop()