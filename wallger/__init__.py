"""
Change your wallpaper from the terminal.
"""

from .core import main
from .wallhaven import wall_run

__all__ = ["main", "wall_run"]

# Package Data
__version__ = "1.2.1"
__description__ = "Wallpaper changer for Linux using images from Wallhaven."
