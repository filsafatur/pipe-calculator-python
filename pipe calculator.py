import tkinter as tk
from tkinter import ttk, messagebox
import math

# /D:/Gemini/python project.py
# Pipe Weight Calculator with dropdowns for size, material and schedule
# Language: English
# GitHub Copilot


# Data: Nominal Pipe Sizes (NPS) with OD (inch) and wall thickness (inch) for common schedules.
# This dataset covers common NPS from 1/8" to 12" and typical schedules (5S, 10S, STD, 40, 80, 160).
# Thickness values are from standard tables (in inches). None means data not available.
PIPE_DB = {
    "1/8": {"OD_in": 0.405, "schedules": {"5S": 0.049, "10S": 0.049, "STD": 0.049, "40": 0.068, "80": 0.095}},
    "1/4": {"OD_in": 0.540, "schedules": {"5S": 0.065, "10S": 0.065, "STD": 0.065, "40": 0.088, "80": 0.120}},
    "3/8": {"OD_in": 0.675, "schedules": {"5S": 0.065, "10S": 0.065, "STD": 0.065, "40": 0.091, "80": 0.126}},
    "1/2": {"OD_in": 0.840, "schedules": {"5S": 0.065, "10S": 0.084, "STD": 0.084, "40": 0.109, "80": 0.147}},
    "3/4": {"OD_in": 1.050, "schedules": {"5S": 0.065, "10S": 0.091, "STD": 0.095, "40": 0.113, "80": 0.154}},
    "1": {"OD_in": 1.315, "schedules": {"5S": 0.065, "10S": 0.109, "STD": 0.109, "40": 0.133, "80": 0.179, "160": 0.337}},
    "1-1/4": {"OD_in": 1.660, "schedules": {"5S": 0.080, "10S": 0.133, "STD": 0.140, "40": 0.140, "80": 0.190}},
    "1-1/2": {"OD_in": 1.900, "schedules": {"5S": 0.083, "10S": 0.145, "STD": 0.145, "40": 0.145, "80": 0.200}},
    "2": {"OD_in": 2.375, "schedules": {"5S": 0.109, "10S": 0.154, "STD": 0.154, "40": 0.154, "80": 0.218, "160": 0.406}},
    "2-1/2": {"OD_in": 2.875, "schedules": {"5S": 0.120, "10S": 0.203, "STD": 0.203, "40": 0.203, "80": 0.276}},
    "3": {"OD_in": 3.500, "schedules": {"5S": 0.120, "10S": 0.216, "STD": 0.216, "40": 0.216, "80": 0.300, "160": 0.500}},
    "4": {"OD_in": 4.500, "schedules": {"5S": 0.120, "10S": 0.237, "STD": 0.237, "40": 0.237, "80": 0.337, "160": 0.600}},
    "5": {"OD_in": 5.563, "schedules": {"5S": 0.134, "10S": 0.258, "STD": 0.258, "40": 0.258, "80": 0.375}},
    "6": {"OD_in": 6.625, "schedules": {"5S": 0.134, "10S": 0.280, "STD": 0.280, "40": 0.280, "80": 0.432, "160": 0.700}},
    "8": {"OD_in": 8.625, "schedules": {"5S": 0.148, "10S": 0.322, "STD": 0.322, "40": 0.322, "80": 0.500}},
    "10": {"OD_in": 10.750, "schedules": {"5S": 0.165, "10S": 0.365, "STD": 0.365, "40": 0.365, "80": 0.500}},
    "12": {"OD_in": 12.750, "schedules": {"5S": 0.177, "10S": 0.406, "STD": 0.406, "40": 0.406, "80": 0.500}},
}

# Material densities (kg/m^3)
MATERIALS = {
    "Carbon steel": 7850,
    "Stainless steel (304/316)": 8000,
    "Copper": 8960,
    "Aluminium": 2700,
    "PVC (rigid)": 1380,
}

INCH_TO_MM = 25.4

def calc_weight_per_m(od_mm, t_mm, density):
    # Ring cross-sectional area (mm^2) = pi*(OD*t - t^2)
    A_mm2 = math.pi * (od_mm * t_mm - t_mm * t_mm)
    A_m2 = A_mm2 / 1e6
    weight_per_m = A_m2 * density  # kg per meter
    return weight_per_m

# GUI
root = tk.Tk()
root.title("Pipe Weight Calculator")

frm = ttk.Frame(root, padding=12)
frm.grid()

ttk.Label(frm, text="Nominal Pipe Size (NPS):").grid(column=0, row=0, sticky="w")
nps_var = tk.StringVar()
nps_cb = ttk.Combobox(frm, textvariable=nps_var, state="readonly", values=list(PIPE_DB.keys()), width=12)
nps_cb.grid(column=1, row=0)
nps_cb.current(8)  # default "2"

ttk.Label(frm, text="Schedule:").grid(column=0, row=1, sticky="w")
sched_var = tk.StringVar()
sched_cb = ttk.Combobox(frm, textvariable=sched_var, state="readonly", width=12)
sched_cb.grid(column=1, row=1)

ttk.Label(frm, text="Material:").grid(column=0, row=2, sticky="w")
mat_var = tk.StringVar()
mat_cb = ttk.Combobox(frm, textvariable=mat_var, state="readonly", values=list(MATERIALS.keys()), width=18)
mat_cb.grid(column=1, row=2)
mat_cb.current(0)

ttk.Label(frm, text="Outside Diameter (mm):").grid(column=0, row=3, sticky="w")
od_label = ttk.Label(frm, text="—")
od_label.grid(column=1, row=3, sticky="w")

ttk.Label(frm, text="Wall thickness (mm):").grid(column=0, row=4, sticky="w")
t_label = ttk.Label(frm, text="—")
t_label.grid(column=1, row=4, sticky="w")

ttk.Label(frm, text="Weight (kg/m):").grid(column=0, row=5, sticky="w")
w_label = ttk.Label(frm, text="—")
w_label.grid(column=1, row=5, sticky="w")

def update_schedules(*args):
    nps = nps_var.get()
    if not nps:
        return
    schedules = list(PIPE_DB[nps]["schedules"].keys())
    sched_cb['values'] = schedules
    sched_cb.current(0)
    update_results()

def update_results(*args):
    nps = nps_var.get()
    sched = sched_var.get()
    mat = mat_var.get()
    if not (nps and sched and mat):
        return
    od_in = PIPE_DB[nps]["OD_in"]
    t_in = PIPE_DB[nps]["schedules"].get(sched)
    if t_in is None:
        messagebox.showerror("Data error", f"No thickness data for {nps} schedule {sched}.")
        return
    od_mm = od_in * INCH_TO_MM
    t_mm = t_in * INCH_TO_MM
    density = MATERIALS[mat]
    weight = calc_weight_per_m(od_mm, t_mm, density)
    od_label.config(text=f"{od_mm:.2f} mm ({od_in:.3f} in)")
    t_label.config(text=f"{t_mm:.3f} mm ({t_in:.4f} in)")
    w_label.config(text=f"{weight:.3f} kg/m")

# Bind events
nps_cb.bind("<<ComboboxSelected>>", lambda e: update_schedules())
sched_cb.bind("<<ComboboxSelected>>", lambda e: update_results())
mat_cb.bind("<<ComboboxSelected>>", lambda e: update_results())

# Initialize
update_schedules()

# Footer: small usage note
ttk.Label(frm, text="Outputs: wall thickness and weight per meter. Dataset covers common NPS and schedules.", foreground="gray").grid(column=0, row=6, columnspan=2, pady=(8,0))

root.mainloop()