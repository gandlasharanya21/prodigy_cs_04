import tkinter as tk

def key_pressed(event):
    key = event.keysym

    with open("log.txt", "a") as file:
        file.write(key + "\n")

    print("Pressed:", key)

root = tk.Tk()
root.title("Keyboard Event Logger")
root.geometry("400x200")

label = tk.Label(
    root,
    text="Click here and press keys",
    font=("Arial", 14)
)
label.pack(pady=50)

root.bind("<Key>", key_pressed)

root.mainloop()