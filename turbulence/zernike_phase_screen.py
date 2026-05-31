# turbulence/zernike_phase_screen.py

import numpy as np

from .zernike import zernike_mode


def generate_zernike_phase_screen(
    N,
    num_modes=15
):

    x = np.linspace(
        -1,
        1,
        N
    )

    y = np.linspace(
        -1,
        1,
        N
    )

    X, Y = np.meshgrid(
        x,
        y
    )

    rho = np.sqrt(
        X**2 + Y**2
    )

    theta = np.arctan2(
        Y,
        X
    )

    mask = rho <= 1

    phase = np.zeros(
        (N, N)
    )

    nm_pairs = [

        (0,0),
        (1,-1),
        (1,1),
        (2,-2),
        (2,0),
        (2,2),
        (3,-3),
        (3,-1),
        (3,1),
        (3,3),
        (4,-4),
        (4,-2),
        (4,0),
        (4,2),
        (4,4)

    ]

    for i in range(
        min(
            num_modes,
            len(nm_pairs)
        )
    ):

        n,m = nm_pairs[i]

        coeff = np.random.normal()

        Z = zernike_mode(
            n,
            m,
            rho,
            theta
        )

        phase += (
            coeff
            *
            Z
            *
            mask
        )

    phase -= np.mean(
        phase[mask]
    )

    phase /= np.std(
        phase[mask]
    )

    phase *= mask

    return phase
