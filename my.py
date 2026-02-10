import tkinter as tk
import random

# Create window
window = tk.Tk()
window.title("Valentine 💕")
window.geometry("500x400")
window.configure(bg="pink")

# Question text
label = tk.Label(
    window,
    text="Will you be my Valentine? 💖",
    font=("Arial", 20),
    bg="pink",
    fg="#d1006c"
)
label.pack(pady=40)

# Message label (empty at first)
message = tk.Label(window, bg="pink", fg="#800040")
message.pack(pady=20)

# Function when YES is clicked
def yes_clicked():
    # Hide buttons
    yes_button.pack_forget()
    no_button.place_forget()

    # Change text
    label.config(text="💘 Date Details 💘")
    message.config(
        text="📍 Place: The lonewolf cafe ☕\n⏰ Time: 4:00 PM",
        font=("Arial", 16)
    )

# Function to move NO button
def move_no(event):
    x = random.randint(0, 400)
    y = random.randint(0, 300)
    no_button.place(x=x, y=y)

# YES button
yes_button = tk.Button(
    window,
    text="Yes 💕",
    font=("Arial", 14),
    bg="#ff4d88",
    fg="white",
    command=yes_clicked
)
yes_button.pack()

# NO button
no_button = tk.Button(
    window,
    text="No 😜",
    font=("Arial", 14),
    bg="#555",
    fg="white"
)
no_button.place(x=200, y=250)

# Make NO button run away
no_button.bind("<Enter>", move_no)

# Run app
window.mainloop()

