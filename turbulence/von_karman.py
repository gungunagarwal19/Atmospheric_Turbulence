import numpy as np


def modified_von_karman(
    f,
    r0,
    L0,
    l0
):

    f0 = 1 / L0

    fm = (
        5.92
        /
        l0
        /
        (2 * np.pi)
    )

    PSD = (
        0.023
        *
        r0**(-5/3)
        *
        np.exp(
            -(f / fm)**2
        )
        /
        (
            (f**2 + f0**2)
            **
            (11/6)
        )
    )

    PSD[0, 0] = 0

    return PSD
