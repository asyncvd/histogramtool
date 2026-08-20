"""HistogramTool: Renders ASCII histograms for numeric columns directly in the terminal."""

__version__ = "1.0.0"

from .core import run
from .cli import main

__all__ = ["main", "run", "__version__"]