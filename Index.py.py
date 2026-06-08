import tkinter as tk
from tkinter import ttk, messagebox
import math

c = 3e8

# ==========================================
# CALCULATE CST PARAMETERS
# ==========================================
def calculate():

    try:

        antenna = antenna_var.get()

        if antenna == "":
            messagebox.showerror("Error", "Select Antenna Type")
            return

        f = float(freq_entry.get())
        f_hz = f * 1e9

        result.delete("1.0", tk.END)

        # =====================================
        # DIPOLE
        # =====================================
        if antenna == "Dipole":

            wavelength = c / f_hz
            wavelength_mm = wavelength * 1000

            d = wavelength_mm / 20
            l = (0.48 * wavelength_mm) - d

            gap = d / 5

            outer_radius = d / 2

            xcenter = 0
            ycenter = 0

            zmin = -l / 2
            zmax = l / 2

            cut_zmin = -gap / 2
            cut_zmax = gap / 2

            output = f"""
=============================
DIPOLE ANTENNA
=============================

Wavelength = {wavelength_mm:.3f} mm

Length (l) = {l:.3f} mm
Diameter (d) = {d:.3f} mm
Gap (g) = {gap:.3f} mm

===== MAIN CYLINDER (Main Body) =====

Outer Radius = {outer_radius:.3f}
Inner Radius = 0

Xcenter = {xcenter}
Ycenter = {ycenter}

Zmin = {zmin:.3f}
Zmax = {zmax:.3f}

===== CYLINDER (Cut) =====

Outer Radius = {outer_radius:.3f}
Inner Radius = 0

Xcenter = {xcenter}
Ycenter = {ycenter}

Zmin = {cut_zmin:.3f}
Zmax = {cut_zmax:.3f}
"""

            result.insert(tk.END, output)

        # =====================================
        # MONOPOLE
        # =====================================
        elif antenna == "Monopole":

            wavelength = c / f_hz
            wavelength_mm = wavelength * 1000

            d = wavelength_mm / 20
            l = (0.24 * wavelength_mm) - d

            outer_radius = d / 2

            monopole_zmin = 0
            monopole_zmax = l

            cut_outer_radius = outer_radius + 0.5

            output = f"""
=============================
MONOPOLE ANTENNA
=============================

Wavelength = {wavelength_mm:.3f} mm

Length (l) = {l:.3f} mm
Diameter (d) = {d:.3f} mm

===== CYLINDER =====

Outer Radius = {outer_radius:.3f}

Zmin = {monopole_zmin:.3f}
Zmax = {monopole_zmax:.3f}

===== GROUND PLANE =====

Xmin = -50
Xmax = 50

Ymin = -50
Ymax = 50

Zmin = -0.02
Zmax = 0

===== CUT =====

Outer Radius = {cut_outer_radius:.3f}
Inner Radius = 0

Zmin = -0.02
Zmax = 0
"""

            result.insert(tk.END, output)

        # =====================================
        # MICROSTRIP
        # =====================================
        elif antenna == "Microstrip":

            er = float(er_entry.get())
            h = float(h_entry.get())

            W = (c/(2*f_hz))*math.sqrt(2/(er+1))
            W = W * 1000

            ee = ((er+1)/2)+(((er-1)/2) *
                             ((1+(10*h/W))**(-0.5)))

            deltaL = h/math.sqrt(ee)

            Le = (c/(2*f_hz*math.sqrt(ee))) * 1000

            L = Le - (2*deltaL)

            Lg = L + (12*h)
            Wg = W + (12*h)

            # -----------------------
            # GROUND
            # -----------------------

            gxmin = -Lg/2
            gxmax = Lg/2

            gymin = -Wg/2
            gymax = Wg/2

            gzmin = 0
            gzmax = 0.035

            # -----------------------
            # SUBSTRATE
            # -----------------------

            sxmin = -Lg/2
            sxmax = Lg/2

            symin = -Wg/2
            symax = Wg/2

            szmin = 0.035
            szmax = 0.035 + 1.6

            # -----------------------
            # PATCH
            # -----------------------

            pxmin = -L/2
            pxmax = L/2

            pymin = -W/2
            pymax = W/2

            pzmin = 0.035 + 1.6
            pzmax = 0.035 + 1.6 + 0.035

            # -----------------------
            # CUT
            # -----------------------

            cxmin = (L/2) - (L/6)
            cxmax = L/2

            cymin = -2.5
            cymax = 2.5

            czmin = 0.035 + 1.6
            czmax = 0.035 + 1.6 + 0.035

            # -----------------------
            # FEEDLINE
            # -----------------------

            fxmin = (L/2) - (L/6)
            fxmax = Lg/2

            fymin = -1.5
            fymax = 1.5

            fzmin = 0.035 + 1.6
            fzmax = 0.035 + 1.6 + 0.035

            output = f"""
=============================
MICROSTRIP PATCH ANTENNA
=============================

Patch Length (L) = {L:.3f} mm
Patch Width (W) = {W:.3f} mm

Ground Length (Lg) = {Lg:.3f} mm
Ground Width (Wg) = {Wg:.3f} mm

=============================
GROUND PLANE
=============================

Xmin = {gxmin:.3f}
Xmax = {gxmax:.3f}

Ymin = {gymin:.3f}
Ymax = {gymax:.3f}

Zmin = {gzmin}
Zmax = {gzmax}

=============================
SUBSTRATE
=============================

Xmin = {sxmin:.3f}
Xmax = {sxmax:.3f}

Ymin = {symin:.3f}
Ymax = {symax:.3f}

Zmin = {szmin:.3f}
Zmax = {szmax:.3f}

=============================
PATCH
=============================

Xmin = {pxmin:.3f}
Xmax = {pxmax:.3f}

Ymin = {pymin:.3f}
Ymax = {pymax:.3f}

Zmin = {pzmin:.3f}
Zmax = {pzmax:.3f}

=============================
CUT
=============================

Xmin = {cxmin:.3f}
Xmax = {cxmax:.3f}

Ymin = {cymin}
Ymax = {cymax}

Zmin = {czmin:.3f}
Zmax = {czmax:.3f}

=============================
FEEDLINE
=============================

Xmin = {fxmin:.3f}
Xmax = {fxmax:.3f}

Ymin = {fymin}
Ymax = {fymax}

Zmin = {fzmin:.3f}
Zmax = {fzmax:.3f}
"""

            result.insert(tk.END, output)

    except Exception as e:
        messagebox.showerror("Error", str(e))

# ==========================================
# SHOW / HIDE MICROSTRIP INPUTS
# ==========================================
def antenna_changed(event):

    if antenna_var.get() == "Microstrip":

        er_label.grid(row=3, column=0, pady=5)
        er_entry.grid(row=3, column=1, pady=5)

        h_label.grid(row=4, column=0, pady=5)
        h_entry.grid(row=4, column=1, pady=5)

    else:

        er_label.grid_remove()
        er_entry.grid_remove()

        h_label.grid_remove()
        h_entry.grid_remove()

# ==========================================
# GUI
# ==========================================
root = tk.Tk()
root.title("AI Antenna CST Parameter Generator")
root.geometry("900x750")

frame = tk.Frame(root)
frame.pack(pady=10)

tk.Label(frame,
         text="Antenna Type").grid(row=0,
                                   column=0)

antenna_var = tk.StringVar()

antenna_combo = ttk.Combobox(
    frame,
    textvariable=antenna_var,
    state="readonly",
    width=25
)

antenna_combo["values"] = (
    "Dipole",
    "Monopole",
    "Microstrip"
)

antenna_combo.grid(row=0,
                   column=1)

antenna_combo.bind(
    "<<ComboboxSelected>>",
    antenna_changed
)

tk.Label(frame,
         text="Frequency (GHz)").grid(row=1,
                                      column=0)

freq_entry = tk.Entry(frame)
freq_entry.grid(row=1,
                column=1)

er_label = tk.Label(frame,
                    text="Dielectric Constant εr")

er_entry = tk.Entry(frame)

h_label = tk.Label(frame,
                   text="Substrate Thickness h (mm)")

h_entry = tk.Entry(frame)

tk.Button(
    root,
    text="Generate CST Parameters",
    command=calculate,
    bg="lightgreen"
).pack(pady=10)

result = tk.Text(
    root,
    width=110,
    height=35,
    font=("Consolas", 10)
)

result.pack()

root.mainloop()