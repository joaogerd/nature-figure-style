import matplotlib
matplotlib.use("Agg")

import matplotlib.pyplot as plt

from nature_figure_style import NatureFigureStyle


def test_single_column_size():
    style = NatureFigureStyle()
    fig, ax = style.create_figure(kind="single", height_mm=65)
    width_mm = style.inch_to_mm(fig.get_figwidth())
    assert abs(width_mm - 89.0) < 0.5
    plt.close(fig)


def test_palette_excludes_black_by_default():
    style = NatureFigureStyle()
    palette = style.get_palette()
    assert "#000000" not in palette
    assert len(palette) == 7


def test_validation_returns_list():
    style = NatureFigureStyle()
    fig, ax = style.create_figure(kind="single", height_mm=65)
    ax.plot([0, 1], [0, 1])
    style.set_axis_labels(ax, "X (unit)", "Y (unit)")
    issues = style.validate_figure(fig, mode="main", target_format="pdf")
    assert isinstance(issues, list)
    plt.close(fig)
