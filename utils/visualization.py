import matplotlib.pyplot as plt


def show_phase(
    phase,
    title
):

    plt.figure(
        figsize=(6, 6)
    )

    plt.imshow(
        phase,
        cmap="jet"
    )

    plt.colorbar(
        label="Phase (rad)"
    )

    plt.title(
        title
    )

    plt.show()
