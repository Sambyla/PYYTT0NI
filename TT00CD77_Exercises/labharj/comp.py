from importlib.resources import files
import tkinter as tk #customisable input window which accepts unicode unlike terminal

import os #im using this to manipulate files
from datetime import datetime

from exep import (optionhandl)
from filehandlr import get_output_folder, get_input_folder, get_unique_filename

def greetings():
    print("\n")
    print("Greetings fellow user! I welcome you to my text cleaner. Please select from following options an action of what do you want to proceed with\n")

def options():
    print("1. Information about this software")
    print("2. Clean your text from AI likeness")
    print("3. Clean selected file from AI likeness")

def info():
    print("This software was made in the purpose of deleting simple unicode watermarking or as the bots call it Character-level oddities of outputted text of several AI bots. This software was done as a exercise so keep that in mind when using this software\n")


#main handler will follow things to right places
def mainhandlr(x):
    x = int(x)
    if x == 2:
        cleartext()
        return
    elif x == 3:
        clearfile()
        return
    else:
        return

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
        
        # print("\nSuoritettu")
        # print(cleaned)
        # print(repr(cleaned)) shows the unicode version
        print("Success the cleanup has been copied to your clipboard.\n(you can test it with the other testing script i mentioned earlier.)")
        root.clipboard_clear()
        root.clipboard_append(cleaned) # copy it to the users clippoard

        root.destroy()

        while True:
            try:
                print("If you want to save this as a file you can input following\n1. to return to main selection\n2. you can save this as a file")
                uinp=input("Input your selection: \n")
                optionhandl(uinp, 3)
                uinp = int(uinp)
            except ValueError as error:
                print(error)
                continue
            if uinp == 1:
                return
            else:
                savetoafile(cleaned)
                return

    print("Please write or paste a maximum of 2048 characters.")
    tk.Button(root, text="Copy test text", command=copy_test).pack() # tk buttons
    tk.Button(root, text="Submit", command=submit).pack(pady=5)
    

    root.mainloop()

def clean(inp):
    cleaned = ""
    cleanables = {#cleanable unicode characters are listed here these are the ones i recearched different chatbots to use most commonly
            "\u200B", "\u200C", "\u200D",
            "\u2060", "\uFEFF", "\u00AD",
            "\U000E0000", "\u00A0", "\u202F",
            "\u2009", "\u200A", "\u200E", "\u200F"
        }
    for char in inp:
            if char in cleanables:
                cleaned += " "
                continue
            else:
                cleaned += char
    return cleaned


def savetoafile(cleaned):
    if cleaned == "":
        return

    folder = get_output_folder()
    name = get_unique_filename(folder)

    filename = os.path.join(folder, name)

    try:
        with open(filename, "w", encoding="utf-8") as file:
            file.write(cleaned)

        print("Success! File saved to:", filename)

    except OSError as e:
        print("File saving failed:", e)


    
def clearfile():
    inboundfolder = os.path.join(
        os.path.dirname(os.path.abspath(__file__)),
        "files", "readablefiles"
    )

    # Check that the input folder exists
    if not os.path.isdir(inboundfolder):
        print("The input folder could not be found.")
        return


    # Ask the user to select a file
    while True:
    # Find all .txt files
        files = []
        print("1. Return to main selection")
        for filename in os.listdir(inboundfolder):
            if filename.lower().endswith(".txt"):
                files.append(filename)
                print(f"{len(files)+1}. Found file: {filename}")

        if not files:
            print("Didn't find any .txt files.")
            return

        try:
            inp = input("Please type the number of the file you want to clean or 1 to return to main selection: \n")
            if inp == '1':
                return
            optionhandl(inp, len(files) + 2) 
            inp = int(inp)
            break
        except ValueError as error:
            print(error)
            continue

    selected_file = files[inp - 2]
    input_path = os.path.join(inboundfolder, selected_file)

    # Read the selected file
    try:
        with open(input_path, "r", encoding="utf-8") as file:
            content = file.read()
    except OSError as e:
        print("Could not read the file:", e)
        return

    # Clean the contents
    cleaned_content = clean(content)

    # Generate the output filename and path
    folder = get_output_folder()
    name = get_unique_filename(folder)
    output_path = os.path.join(folder, name)

    # Save the cleaned file
    try:
        with open(output_path, "w", encoding="utf-8") as file:
            file.write(cleaned_content)

        print("Success! Cleaned file saved to:", output_path)

    except OSError as e:
        print("File saving failed:", e)
        