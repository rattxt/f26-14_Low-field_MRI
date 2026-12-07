import numpy as np
import matplotlib.pyplot as plt

data = np.load("data/adc_collect_20261112_114813_rep0.npz", allow_pickle=True)

print("Fields:", data.files)
for field in data.files:
    arr = data[field]

    print(f"\n{field}")
    print("  Shape:", arr.shape)
    print("  Dtype:", arr.dtype)

    if arr.ndim == 0:
        print("  Value:", arr.item())
    elif arr.dtype.names:
        print("  Structured fields:", arr.dtype.names)
        print("  First 5 entries:", arr[:5])
    elif arr.dtype == object:
        print("  Contents:", repr(arr.item() if arr.size == 1 else arr[:5]))
    else:
        print("  First 10 values:", arr.flat[:10])

rx0 = data["rx0"]
rx_t_us = float(data["rx_t_us"].item())

# Relative time axis, starting at the first acquired sample
time_us = np.arange(len(rx0)) * rx_t_us

fig, ax = plt.subplots(3, 1, figsize=(10, 8), sharex=True)

ax[0].plot(time_us, rx0.real)
ax[0].set_ylabel("I (Real)")
ax[0].grid()

ax[1].plot(time_us, rx0.imag)
ax[1].set_ylabel("Q (Imaginary)")
ax[1].grid()

ax[2].plot(time_us, np.abs(rx0))
ax[2].set_ylabel("Magnitude")
ax[2].set_xlabel("Time (µs)")
ax[2].grid()

plt.tight_layout()
plt.show()