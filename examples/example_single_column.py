import numpy as np
import matplotlib.pyplot as plt

from nature_figure_style import NatureFigureStyle


def main():
    style = NatureFigureStyle()
    fig, ax = style.create_figure(kind="single", height_mm=65)

    x = np.linspace(0, 10, 100)
    ax.plot(x, np.sin(x), label="Experiment")

    style.set_axis_labels(ax, "Time (h)", "Response (a.u.)")
    style.apply_to_axes(ax, despine_top=True, despine_right=True)
    style.style_legend(ax)

    style.export(fig, "example_single_column.pdf", mode="main")
    plt.close(fig)


if __name__ == "__main__":
    main()
