import numpy as np
import matplotlib.pyplot as plt

def get_valid_input(prompt):
    """Ensures the user enters a valid numerical value."""
    while True:
        try:
            value = float(input(prompt))
            if value <= 0:
                print("⚠️ Please enter a positive value.")
                continue
            return value
        except ValueError:
            print("❌ Invalid input! Please enter a numeric value (e.g., 230).")

print("--- ⚡ Day 02: AC vs DC Signal Visualizer ⚡ ---")

# 1. Get User Inputs
vm = get_valid_input("Enter Peak Voltage (Vm) [e.g., 230]: ")
freq = get_valid_input("Enter Frequency (Hz) [e.g., 50]: ")

# 2. Time Array (Focusing on 2 cycles for better visibility)
# Time = 1/freq. To see 2 cycles, we use 2/freq.
t = np.linspace(0, 2/freq, 1000) 

# 3. Signal Calculation
# AC: Vm * sin(2 * pi * f * t)
ac_signal = vm * np.sin(2 * np.pi * freq * t)

# DC: Stable line at the same Vm level
dc_signal = np.ones_like(t) * vm

# 4. Professional Visualization
plt.figure(figsize=(10, 6))

plt.plot(t, ac_signal, label=f"AC Signal ({freq}Hz)", color='#FF5733', linewidth=2)
plt.plot(t, dc_signal, label=f"DC Signal ({vm}V)", color='#3357FF', linestyle='--', linewidth=2)

# Styling for Engineering Reports
plt.title(f"Voltage Comparison: AC vs DC ({vm}V Peak)", fontsize=14)
plt.xlabel("Time (Seconds)", fontsize=12)
plt.ylabel("Voltage (V)", fontsize=12)
plt.axhline(0, color='black', linewidth=1) # Zero line
plt.grid(True, linestyle=':', alpha=0.7)
plt.legend(loc="upper right")

plt.tight_layout()
plt.show()
