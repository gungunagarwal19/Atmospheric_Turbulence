"""turbulence/compare.py

Show side-by-side comparison of Zernike and Fourier phase screens
and display their difference plus basic statistics (RMSE, mean abs).
"""

import numpy as np
import matplotlib.pyplot as plt


def compare_screens(zernike, fourier):

    diff = fourier - zernike

    rmse = np.sqrt(np.mean((diff)**2))
    mean_abs = np.mean(np.abs(diff))

    fig, ax = plt.subplots(1, 3, figsize=(15, 5))

    im0 = ax[0].imshow(zernike, cmap="jet")
    ax[0].set_title("Zernike Screen")
    fig.colorbar(im0, ax=ax[0], fraction=0.046, pad=0.04, label="Phase (rad)")

    im1 = ax[1].imshow(fourier, cmap="jet")
    ax[1].set_title("Fourier Screen")
    fig.colorbar(im1, ax=ax[1], fraction=0.046, pad=0.04, label="Phase (rad)")

    im2 = ax[2].imshow(diff, cmap="seismic")
    ax[2].set_title(f"Difference (Fourier - Zernike)\nRMSE={rmse:.3f}, Mean|Δ|={mean_abs:.3f}")
    fig.colorbar(im2, ax=ax[2], fraction=0.046, pad=0.04, label="Phase difference (rad)")

    plt.tight_layout()
    plt.show()
