import matplotlib.pyplot as plt
import pandas as pd
import numpy as np


print("Leser Bode.csv...")
data = pd.read_csv('Bode.csv', skiprows=25)


frequency = data['Frequency (Hz)'].values
ch1_mag = data['Channel 1 Magnitude (dB)'].values
ch2_mag = data['Channel 2 Magnitude (dB)'].values

freq1 = 2962.5
freq2 = 3950


mag1 = np.interp(freq1, frequency, ch2_mag)
mag2 = np.interp(freq2, frequency, ch2_mag)


plt.figure(figsize=(12, 8))
plt.plot(frequency, ch1_mag, 'orange', linewidth=2.5, label='$V_{inn}$')
plt.plot(frequency, ch2_mag, 'blue', linewidth=2.5, label='$V_{out}$')

plt.axhline(-3, color='gray', linestyle='--', linewidth=1)
plt.axhline(-10, color='gray', linestyle='--', linewidth=1)

plt.axvline(freq1, color='red', linestyle='-', linewidth=2)
plt.axvline(freq2, color='red', linestyle='-', linewidth=2)
plt.plot(freq1, mag1, 'o', color='blue', markersize=10, 
         label=f'A = ({freq1:.0f} Hz, {mag1:.2f} dB)')
plt.plot(freq2, mag2, 'o', color='red', markersize=10,
         label=f'B = ({freq2:.0f} Hz, {mag2:.2f} dB)')

plt.xlabel('Frekvens', fontsize=14)
plt.ylabel('dB', fontsize=14)
plt.title('Amplituderespons', fontsize=16)
plt.grid(True, alpha=0.4)
plt.legend(fontsize=11, loc='upper right')
plt.xlim(1000, 11000)
plt.ylim(-50, 10)

plt.tight_layout()
plt.savefig('amplituderespons.png', dpi=150)
print(f"\n✓ Plot lagret som 'amplituderespons.png'")

print(f"\nResultater:")
print(f"  Ved {freq1} Hz: {mag1:.2f} dB")
print(f"  Ved {freq2} Hz: {mag2:.2f} dB")

plt.show()