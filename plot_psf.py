import numpy as np
from matplotlib.colors import LogNorm
import matplotlib.pyplot as plt
import exit_pupils, utils

# Get the image --- in this example case an hexagonal pupil:
image = exit_pupils.hexagonal(size = 1024)

# Generate the FFT:
u, v, fk = utils.fk_integral(image)

# Get the normalized amplitude:
PSF = np.abs(fk)**2
PSF = PSF / np.max(PSF)

# And now plot both the pupil and the resulting PSF:

fig, axes = plt.subplots(2, 1, figsize=(6, 8), layout="constrained")

# Plot the exit pupil:
axes[0].imshow(image, cmap="inferno")
axes[0].text(
    0.96, 0.94, "Exit pupil",
    transform=axes[0].transAxes,
    ha="right", va="top",
    color="white", fontsize=12, fontweight="bold",
    bbox=dict(boxstyle="round,pad=0.2", facecolor="black", alpha=0.5)
)

# Bottom image
axes[1].imshow(PSF, cmap="inferno",
               interpolation = 'none',
               norm = LogNorm(vmin=1e-7, vmax=1e-3, clip = True)
)

axes[1].text(
    0.96, 0.94, "PSF",
    transform=axes[1].transAxes,
    ha="right", va="top",
    color="white", fontsize=12, fontweight="bold",
    bbox=dict(boxstyle="round,pad=0.2", facecolor="black", alpha=0.5)
)

plt.show()
