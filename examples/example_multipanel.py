import numpy as np
import matplotlib.pyplot as plt

from nature_figure_style import NatureFigureStyle


def main():
    style = NatureFigureStyle()

    fig, axes = style.create_multipanel_figure(
        nrows=2,
        ncols=2,
        kind="double",
        height_mm=120,
        label_panels=True,
    )

    x = np.linspace(0, 10, 100)

    for i, ax in enumerate(axes):
        ax.plot(x, np.sin(x + i), label=f"Series {i + 1}")
        style.set_axis_labels(ax, "Time (h)", "Value (unit)")
        style.apply_to_axes(ax, despine_top=True, despine_right=True)
        style.style_legend(ax)

    style.export(fig, "example_multipanel.pdf", mode="main")
    plt.close(fig)


if __name__ == "__main__":
    main()
