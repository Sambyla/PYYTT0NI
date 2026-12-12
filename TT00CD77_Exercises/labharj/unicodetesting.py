
import tkinter as tk

root = tk.Tk()
root.title("Unicode test")

text_box = tk.Text(root, height=5, width=40)
text_box.pack()

# Insert an actual zero-width space
test_string = "this" + chr(8203) + "is a test lol"

text_box.insert("1.0", test_string)

def check():
    inp = text_box.get("1.0", "end-1c")
    print("Received:", repr(inp))
    print("Zero-width space found:", chr(8203) in inp)
def copy_test():
    root.clipboard_clear()
    root.clipboard_append("this" + chr(8203) + "is a test lol")
    root.update()

tk.Button(root, text="Copy test text", command=copy_test).pack()
tk.Button(root, text="Test", command=check).pack()

root.mainloop()
