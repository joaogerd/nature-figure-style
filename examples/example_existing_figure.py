import numpy as np
import matplotlib.pyplot as plt

from nature_figure_style import NatureFigureStyle


def main():
    x = np.linspace(0, 10, 100)

    fig, ax = plt.subplots(figsize=(5, 3))
    ax.plot(x, np.sin(x), label="A")
    ax.plot(x, np.cos(x), label="B")
    ax.set_xlabel("Time (h)")
    ax.set_ylabel("Signal (unit)")
    ax.legend()

    style = NatureFigureStyle()
    style.set_global_style()
    style.apply_to_figure(fig)

    issues = style.validate_figure(fig, mode="main", target_format="pdf")
    for issue in issues:
        print("[WARNING]", issue)

    style.export(fig, "example_existing_figure.pdf", mode="main")
    plt.close(fig)


if __name__ == "__main__":
    main()
