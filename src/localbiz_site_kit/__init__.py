"""Generate an accessible single-page website for a local business."""

from .config import BusinessConfig, ConfigError, load_config
from .render import render_html

__all__ = ["BusinessConfig", "ConfigError", "load_config", "render_html"]
__version__ = "0.1.0"
