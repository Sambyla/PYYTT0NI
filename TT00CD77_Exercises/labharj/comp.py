import tkinter as tk #customisable input window which accepts unicode


def greetings():
    print("Greetings fellow user! I welcome you to my text cleaner. Please select from following options an action of what do you want to proceed with")

def options():
    print("0. Information about this software")
    print("1. Clean your text from AI likeness")

def info():
    print("This ware was made in the purpose of deleting simple watermarking or as the bots call it Character-level oddities of outputted text of several AI bots. This software was done as a exercise further more legality, security, terms of usage etc. is at users own risk when using the software.")


#main handler will follow things to right places
def mainhandlr(x):
    if x == 1:
        cleartext()
        return

def cleartext():
    cleanables = {
    "\u200B",  # Zero-width space
    "\u200C",  # Zero-width non-joiner
    "\u200D",  # Zero-width joiner
    "\u2060",  # Word joiner
    "\uFEFF",  # Zero-width no-break space / BOM
    "\u00AD",  # Soft hyphen
    "\U000E0000", # Tag character
    "\u00A0",  # Non-breaking space
    "\u202F",  # Narrow no-break space
    "\u2009",  # Thin space
    "\u200A",  # Hair space
    "\u200E",  # Left-to-right mark
    "\u200F"   # Right-to-left mark
    }

    
import tkinter as tk

def cleartext():
    

    # Tkinter box settings
    root = tk.Tk()
    root.title("Text to be cleared")

    text_box = tk.Text(root, height=10, width=50)
    text_box.pack(padx=10, pady=10)

    def copy_test():# a button to test this function if youre lazy. (unicode characters like the longspace also wont show up in the pasting section but it is there and will be removed. You can go see it yourself in my unicodetesting.py)
        root.clipboard_clear()
        root.clipboard_append("this" + chr(8203) + "is a test lol")
        root.update()

    def submit():
        inp = text_box.get("1.0", "end-1c")
        if inp == "":
            root.destroy()
            return

        elif len(inp) > 2048:
            print("Your input is too long. Please shorten it.")
            return
        
        cleaned=clean(inp)

        print("\nSuoritettu")
        print(cleaned)
        print(repr(cleaned))
        root.destroy()

    print("Please write or pastee a maximum of 2048 characters.")
    tk.Button(root, text="Copy test text", command=copy_test).pack()
    tk.Button(root, text="Submit", command=submit).pack(pady=5)
    

    root.mainloop()

def clean(inp):
    cleaned = ""
    cleanables = {
            "\u200B", "\u200C", "\u200D",
            "\u2060", "\uFEFF", "\u00AD",
            "\U000E0000", "\u00A0", "\u202F",
            "\u2009", "\u200A", "\u200E", "\u200F"
        }
    for char in inp:
            if char in cleanables:
                continue
            else:
                cleaned += char
    return cleaned