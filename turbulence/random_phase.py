import numpy as np


def generate_random_complex(N):

    real = np.random.normal(
        size=(N, N)
    )

    imag = np.random.normal(
        size=(N, N)
    )

    return (
        real
        +
        1j * imag
    )
