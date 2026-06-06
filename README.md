# Nature Figure Style

`nature-figure-style` is a small Python/Matplotlib helper package for producing
scientific figures inspired by the official **Nature Research Figure Guide**.

It is designed for two workflows:

1. applying a Nature-inspired style to an existing Matplotlib figure;
2. creating new publication-ready figures with standard dimensions, fonts,
   line widths, panel labels, accessible colours and export settings.

> Important: this package helps enforce technical and visual conventions, but it
> does not guarantee editorial acceptance. Scientific clarity, image integrity,
> figure composition and journal-specific final checks still require human review.

## Implemented recommendations

The package implements or checks several recommendations from the Nature guide:

- single-column width: **89 mm**;
- double-column width: **183 mm**;
- maximum main figure height: **170 mm**;
- sans-serif font family with Arial/Helvetica-compatible fallback;
- ordinary text mostly between **5 and 7 pt**;
- panel labels as lowercase bold letters at **8 pt**;
- editable text in PDF/EPS/SVG outputs;
- no background gridlines by default;
- colour-blind-accessible palette;
- high-resolution raster export when needed;
- validation warnings for common issues.

Some defaults are derived best practices rather than explicit Nature rules, such as
linewidth defaults, constrained layout and automatic contrast checking.

## Installation

From the repository root:

```bash
pip install -e .
```

For development:

```bash
pip install -e ".[dev]"
```

## Basic usage

```python
import numpy as np
from nature_figure_style import NatureFigureStyle

style = NatureFigureStyle()
fig, ax = style.create_figure(kind="single", height_mm=65)

x = np.linspace(0, 10, 100)
ax.plot(x, np.sin(x), label="Experiment")

style.set_axis_labels(ax, "Time (h)", "Response (a.u.)")
style.apply_to_axes(ax, despine_top=True, despine_right=True)
style.style_legend(ax)

style.export(fig, "figure.pdf", mode="main")
```

## Apply style to an existing figure

```python
import matplotlib.pyplot as plt
import numpy as np
from nature_figure_style import NatureFigureStyle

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
style.export(fig, "existing_figure_restyled.pdf", mode="main")
```

## Multi-panel figure

```python
import numpy as np
from nature_figure_style import NatureFigureStyle

style = NatureFigureStyle()

fig, axes = style.create_multipanel_figure(
    nrows=2,
    ncols=2,
    kind="double",
    height_mm=120,
)

x = np.linspace(0, 10, 100)

for i, ax in enumerate(axes):
    ax.plot(x, np.sin(x + i), label=f"Series {i + 1}")
    style.set_axis_labels(ax, "Time (h)", "Value (unit)")
    style.apply_to_axes(ax, despine_top=True, despine_right=True)
    style.style_legend(ax)

style.export(fig, "multipanel_figure.pdf", mode="main")
```

## Validation

```python
issues = style.validate_figure(fig, mode="main", target_format="pdf")

for issue in issues:
    print("[WARNING]", issue)
```

## Repository structure

```text
nature-figure-style/
├── README.md
├── LICENSE
├── pyproject.toml
├── src/
│   └── nature_figure_style/
│       ├── __init__.py
│       └── style.py
├── examples/
│   ├── example_single_column.py
│   ├── example_existing_figure.py
│   └── example_multipanel.py
└── tests/
    └── test_style.py
```

## License

The included license file uses LGPL-3.0-or-later. Adjust this if your repository
uses another license.
