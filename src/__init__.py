"""
MCP Learning Project - Source Package

This package contains all the source code for the MCP learning project.
It includes core MCP server components, modules, shared utilities, and web interface.
"""

__version__ = "1.0.0"
__author__ = "Your Name"
__email__ = "your.email@example.com"

# Import main components for easy access
from .main import main
from .config import get_settings

__all__ = ["main", "get_settings"] 