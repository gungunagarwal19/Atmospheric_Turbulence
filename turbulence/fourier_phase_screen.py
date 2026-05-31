# turbulence/fourier_phase_screen.py

import numpy as np

from .frequency_grid import create_frequency_grid
from .von_karman import modified_von_karman
from .random_phase import generate_random_complex


def generate_fourier_phase_screen(
    N,
    D,
    r0,
    L0,
    l0
):

    f = create_frequency_grid(
        N,
        D
    )

    PSD = modified_von_karman(
        f,
        r0,
        L0,
        l0
    )

    rand = generate_random_complex(
        N
    )

    phase_ft = (
        rand
        *
        np.sqrt(PSD)
    )

    phase = np.real(
        np.fft.ifft2(
            np.fft.ifftshift(
                phase_ft
            )
        )
    )

    phase -= np.mean(
        phase
    )

    phase /= np.std(
        phase
    )

    return phase
