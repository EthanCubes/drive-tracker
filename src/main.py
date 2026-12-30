import tkinter as tk
import csv

from pathlib import Path


# Fetch location data from file
desktop_path = Path.home() / "Desktop"
csv_path = desktop_path / "locations.csv"
locations = []
location_addresses = []
with open(csv_path, "r", newline="", encoding="utf-8") as file:
    reader = csv.reader(file)

    next(reader)  # Skip header

    for row in reader:
        locations.append(row[0])
        location_addresses.append(row[1])

def calculate():
    lbl3.configure(text = "button pressed")

# Launch the tkinter window
root = tk.Tk()

root.title("Drive Tracker")
root.geometry("854x480")

lbl = tk.Label(root, text = "Select Starting Point")
lbl.grid(row=0,column=0)

opt = tk.StringVar(value=locations[0])
tk.OptionMenu(root, opt, *locations).grid(row=0,column=1)

lbl2 = tk.Label(root, text = "Select Destination")
lbl2.grid(row=1,column=0)

opt2 = tk.StringVar(value=locations[-1])
tk.OptionMenu(root, opt2, *locations).grid(row=1,column=1)

btn = tk.Button(root, text = "Calculate Distance", command=calculate)
btn.grid(row=2,column=1)

lbl3 = tk.Label(root, text = "")
lbl3.grid(row=3,column=1)

root.mainloop()
