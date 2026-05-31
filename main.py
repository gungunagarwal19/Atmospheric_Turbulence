from config import *

from turbulence.fourier_phase_screen import (
    generate_fourier_phase_screen
)

from turbulence.zernike_phase_screen import (
    generate_zernike_phase_screen
)

from turbulence.compare import (
    compare_screens
)

from utils.visualization import (
    show_phase
)

from utils.save_output import (
    save_phase
)


def main():

    fourier = generate_fourier_phase_screen(
        N,
        D,
        r0,
        L0,
        l0
    )

    zernike = generate_zernike_phase_screen(
        N,
        NUM_ZERNIKE_MODES
    )

    # Show a single comparison window with both screens and the difference
    compare_screens(
        zernike,
        fourier
    )

    save_phase(
        fourier,
        FOURIER_IMAGE,
        FOURIER_DATA
    )

    save_phase(
        zernike,
        ZERNIKE_IMAGE,
        ZERNIKE_DATA
    )

    print(
        "Both phase screens generated successfully"
    )


if __name__ == "__main__":
    main()
