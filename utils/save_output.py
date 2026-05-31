import matplotlib.pyplot as plt
import numpy as np
import os


def save_phase(
    phase,
    image_path,
    data_path
):

    os.makedirs(
        os.path.dirname(
            image_path
        ),
        exist_ok=True
    )

    os.makedirs(
        os.path.dirname(
            data_path
        ),
        exist_ok=True
    )

    plt.imsave(
        image_path,
        phase,
        cmap='jet'
    )

    np.save(
        data_path,
        phase
    )
