import os
from datetime import datetime
from tkinter import Tk, filedialog

root = Tk()
root.withdraw()

base_path = filedialog.askdirectory(title="Select the folder containing subfolders")

if not base_path:
    print("No folder selected. Exiting.")
    exit()

timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
output_file = f"dlclist_{timestamp}.txt"

folders = [name for name in os.listdir(base_path)
           if os.path.isdir(os.path.join(base_path, name))]

with open(output_file, "w", encoding="utf-8") as f:
    for folder in folders:
        f.write(f"<Item>dlcpacks:/{folder}/</Item>\n")

print(f"Done! Lines have been saved to {output_file}")
