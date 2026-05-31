# turbulence/zernike.py

import numpy as np
import math


def radial_polynomial(
    n,
    m,
    rho
):

    m = abs(m)

    R = np.zeros_like(rho)

    for k in range(
        (n - m)//2 + 1
    ):

        coeff = (
            (-1)**k
            *
            math.factorial(n-k)
            /
            (
                math.factorial(k)
                *
                math.factorial(
                    (n+m)//2-k
                )
                *
                math.factorial(
                    (n-m)//2-k
                )
            )
        )

        R += (
            coeff
            *
            rho**(
                n-2*k
            )
        )

    return R


def zernike_mode(
    n,
    m,
    rho,
    theta
):

    R = radial_polynomial(
        n,
        m,
        rho
    )

    if m >= 0:

        return (
            R
            *
            np.cos(
                m*theta
            )
        )

    else:

        return (
            R
            *
            np.sin(
                abs(m)*theta
            )
        )
