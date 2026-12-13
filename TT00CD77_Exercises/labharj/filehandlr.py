
import os
from datetime import datetime


def get_output_folder():
    folder = os.path.join(
        os.path.dirname(os.path.abspath(__file__)),
        "files",
        "outputted"
    )

    os.makedirs(folder, exist_ok=True)

    return folder
def get_input_folder():
    folder = os.path.join(
        os.path.dirname(os.path.abspath(__file__)),
        "files",
        "readablefiles"
    )

    os.makedirs(folder, exist_ok=True)

    return folder

def get_unique_filename(folder):
    base_name = datetime.now().strftime("%Y.%m.%d")

    name = f"{base_name}.txt"
    counter = 1

    while os.path.exists(os.path.join(folder, name)):
        name = f"{base_name}_{counter}.txt"
        counter += 1

    return name
