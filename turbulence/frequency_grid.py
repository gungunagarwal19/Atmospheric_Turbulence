import numpy as np


def create_frequency_grid(N, D):

    delta = D / N

    fx = np.fft.fftfreq(
        N,
        d=delta
    )

    fy = np.fft.fftfreq(
        N,
        d=delta
    )

    FX, FY = np.meshgrid(
        fx,
        fy
    )

    f = np.sqrt(
        FX**2 + FY**2
    )

    return f
