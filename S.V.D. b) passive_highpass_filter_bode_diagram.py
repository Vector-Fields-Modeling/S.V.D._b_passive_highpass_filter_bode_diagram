import numpy as np 
import matplotlib.pyplot as plt 

# --- 1. Corrected Filter Parameters (Direct Unified Node) --- 
R_load = 1e6 # Load resistance (1 MOhm from the oscilloscope) 
C_total = 5.56e-12 # Unified node capacitance (5.56 pF direct, not in series) 

# Frequency range for log scale (from 1 Hz to 100 MHz) 
frequencies = np.logspace(0, 8, 1000) 
omega = 2 * np.pi * frequencies 

# --- 2. Passive High-Pass Filter Transfer Function --- 
# Frequency response magnitude 
H_magnitude = (R_load * C_total * omega) / np.sqrt(1 + (R_load * C_total * omega)**2) 

# Conversion to logarithmic Decibel scale (dB) 
H_dB = 20 * np.log10(H_magnitude) 

# Exact cutoff frequency (f_c) where the signal drops by 3 dB 
f_c = 1 / (2 * np.pi * R_load * C_total) 

# --- 3. Bode Diagram Rendering According to Layout Specifications --- 
plt.rcParams['savefig.dpi'] = 300
fig, ax = plt.subplots(figsize=(10, 6), dpi=100) 
ax.semilogx(frequencies, H_dB, 'm-', linewidth=2.5, label='Node Filter Response') 
ax.axvline(x=f_c, color='k', linestyle='--', alpha=0.7, label=f'Cutoff Frequency ($f_c$ = {f_c/1e3:.2f} kHz)') 
ax.axhline(y=-3, color='gray', linestyle=':', alpha=0.5) 

# --- FONT ENLARGEMENT AND TEXT COMPONENT ALIGNMENT --- 
# Title above the plot with large font (16pt) 
ax.set_title('Phase 3: Bode Diagram of the Equivalent Node-Instrumentation Filter', 
             fontsize=16, fontweight='bold', rotation=0, pad=20) 

# Horizontal axis (Frequency) below the plot with large font (14pt) 
ax.set_xlabel('Frequency (Hz) - Logarithmic Scale', fontsize=14, rotation=0, labelpad=15) 

# Vertical axis (Gain) to the left with large font (14pt) and 90° rotation 
ax.set_ylabel('Gain (dB)', fontsize=14, rotation=90, labelpad=15) 

# Limits and standard grid (Intact Cartesian physics) 
ax.set_ylim([-60, 5]) 
ax.grid(True, which="both", ls="-", alpha=0.2) 

# Legend adjustment and font size increase (12pt) 
ax.legend(loc='lower right', fontsize=12) 

# --- AXIS LABELS ENLARGEMENT (WITHOUT REVERSAL EFFECT) --- 
ax.tick_params(axis='both', which='both', labelsize=14, pad=10) 
fig.canvas.draw() # Internally generates texts before rendering 

# Axis tick rotation settings 
plt.setp(ax.get_yticklabels(), rotation=0) 
plt.setp(ax.get_xticklabels(), rotation=0) 

# --- FINAL EDITORIAL ADJUSTMENTS --- 
plt.tight_layout() 
plt.show() 
