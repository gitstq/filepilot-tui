#!/usr/bin/env python3
"""
🦞 FilePilot-TUI Color Scheme
颜色方案管理 - 支持多种主题
"""

import curses
from typing import Dict


class ColorScheme:
    """Color scheme manager for terminal UI."""

    def __init__(self, theme: str = "default"):
        self.theme = theme
        self.colors: Dict[str, int] = {}
        self._init_color_pairs()

    def _init_color_pairs(self):
        """Initialize color pairs for curses."""
        # Define color pairs
        curses.init_pair(1, curses.COLOR_WHITE, curses.COLOR_BLACK)    # default
        curses.init_pair(2, curses.COLOR_CYAN, curses.COLOR_BLACK)     # directory
        curses.init_pair(3, curses.COLOR_WHITE, curses.COLOR_BLACK)    # file
        curses.init_pair(4, curses.COLOR_BLACK, curses.COLOR_CYAN)     # selected
        curses.init_pair(5, curses.COLOR_YELLOW, curses.COLOR_BLACK)   # header
        curses.init_pair(6, curses.COLOR_GREEN, curses.COLOR_BLACK)    # status
        curses.init_pair(7, curses.COLOR_MAGENTA, curses.COLOR_BLACK)  # preview
        curses.init_pair(8, curses.COLOR_RED, curses.COLOR_BLACK)      # error
        curses.init_pair(9, curses.COLOR_BLUE, curses.COLOR_BLACK)     # border
        curses.init_pair(10, curses.COLOR_GREEN, curses.COLOR_BLACK)   # success
        curses.init_pair(11, curses.COLOR_YELLOW, curses.COLOR_BLACK)  # warning
        curses.init_pair(12, curses.COLOR_CYAN, curses.COLOR_BLACK)    # ai

    def init_colors(self):
        """Initialize colors (called after curses init)."""
        if curses.has_colors():
            curses.start_color()
            curses.use_default_colors()
            self._init_color_pairs()

    def get(self, element: str) -> int:
        """Get color attribute for UI element."""
        color_map = {
            "default": curses.color_pair(1),
            "directory": curses.color_pair(2),
            "file": curses.color_pair(3),
            "selected": curses.color_pair(4),
            "header": curses.color_pair(5),
            "status": curses.color_pair(6),
            "preview": curses.color_pair(7),
            "error": curses.color_pair(8),
            "border": curses.color_pair(9),
            "success": curses.color_pair(10),
            "warning": curses.color_pair(11),
            "ai_text": curses.color_pair(12),
            "status_path": curses.color_pair(5),
            "status_info": curses.color_pair(7),
            "status_mode": curses.color_pair(6),
            "status_message": curses.color_pair(10),
            "status_hint": curses.color_pair(9),
            "preview_header": curses.color_pair(5),
            "preview_info": curses.color_pair(9),
            "preview_text": curses.color_pair(1),
        }
        return color_map.get(element, curses.color_pair(1))
