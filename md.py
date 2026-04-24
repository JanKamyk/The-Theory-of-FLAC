import numpy as np
import matplotlib.pyplot as plt
import textwrap

fs = 50
f_sig = 1
delta = 0.15
t_end = 2.0
t = np.arange(0, t_end, 1/fs)

y_continuous = np.sin(2 * np.pi * f_sig * t)

y_staircase = np.zeros(len(t))
bitstream = np.zeros(len(t))

y_staircase[0] = y_continuous[0]

for i in range(1, len(t)):
    if y_continuous[i] >= y_staircase[i-1]:
        bitstream[i] = 1
        y_staircase[i] = y_staircase[i-1] + delta
    else:
        bitstream[i] = 0
        y_staircase[i] = y_staircase[i-1] - delta


bit_string = ''.join(str(int(b)) for b in bitstream)

bit_string_wrapped = textwrap.fill(bit_string, width=90)

plt.figure(figsize=(12, 7))

plt.plot(t, y_continuous, label='Sygnał oryginalny (Sinusoida)', color='royalblue', linewidth=3)
plt.step(t, y_staircase, where='post', label='Aproksymacja (Modulacja Delta)', color='crimson', linewidth=2)

plt.title('Modulacja Delta - Klasyczna Sinusoida', fontsize=15, fontweight='bold')
plt.ylabel('Amplituda')
plt.xlabel('Czas [s]')
plt.legend(loc='upper right')
plt.grid(True, linestyle='--', alpha=0.7)

plt.subplots_adjust(bottom=0.25)

plt.figtext(0.5, 0.05, f"Wygenerowany strumień danych:\n{bit_string_wrapped}", 
            ha="center", fontsize=11, family='monospace', 
            bbox=dict(boxstyle="round,pad=0.5", facecolor="#f8f9fa", edgecolor="gray", alpha=0.9))

plt.show()