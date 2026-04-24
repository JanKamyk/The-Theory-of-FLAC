import numpy as np
import matplotlib.pyplot as plt

def calculate_autocorr(x, max_lag=50):
    autocorr = np.correlate(x, x, mode='full')
    autocorr = autocorr[len(x)-1:]
    autocorr = autocorr / autocorr[0]
    return autocorr[:max_lag]

fs = 1000
t = np.arange(0, 0.5, 1/fs)

signal_smooth = np.sin(2 * np.pi * 10 * t)

np.random.seed(42) 
signal_random = np.random.randn(len(t))

max_lag = 50
lags = np.arange(0, max_lag)

autocorr_smooth = calculate_autocorr(signal_smooth, max_lag)
autocorr_random = calculate_autocorr(signal_random, max_lag)

fig, axs = plt.subplots(2, 2, figsize=(15, 8))
fig.suptitle('Po co nam Autokorelacja? Porównanie dwóch skrajnych sygnałów', fontsize=16, fontweight='bold')

axs[0, 0].plot(t[:100], signal_smooth[:100], color='royalblue', linewidth=2)
axs[0, 0].set_title('Sygnał 1: Gładka fala (Wysoce przewidywalny)', fontweight='bold')
axs[0, 0].set_ylabel('Amplituda')
axs[0, 0].grid(True, linestyle='--', alpha=0.7)

axs[1, 0].stem(lags, autocorr_smooth, linefmt='royalblue', markerfmt='bo', basefmt='k-')
axs[1, 0].set_title('Autokorelacja Sygnału 1', fontweight='bold')
axs[1, 0].set_ylabel('Zgodność (Znormalizowana)')
axs[1, 0].set_xlabel('Przesunięcie (Lag j)')
axs[1, 0].grid(True, linestyle='--', alpha=0.7)

axs[0, 1].plot(t[:100], signal_random[:100], color='crimson', linewidth=1.5)
axs[0, 1].set_title('Sygnał 2: Szum losowy (Nieprzewidywalny)', fontweight='bold')
axs[0, 1].grid(True, linestyle='--', alpha=0.7)

axs[1, 1].stem(lags, autocorr_random, linefmt='crimson', markerfmt='ro', basefmt='k-')
axs[1, 1].set_title('Autokorelacja Sygnału 2', fontweight='bold')
axs[1, 1].set_xlabel('Przesunięcie (Lag j)')
axs[1, 1].grid(True, linestyle='--', alpha=0.7)

plt.tight_layout()
plt.subplots_adjust(top=0.88)
plt.show()