#!/usr/bin/env python3
"""
🦞 FilePilot-TUI Status Bar
状态栏组件 - 显示当前路径、文件信息和操作状态
"""

import os
import curses
from typing import Optional

from filepilot.utils.colors import ColorScheme


class StatusBar:
    """Status bar for displaying current state information."""

    def __init__(self, window, colors: ColorScheme):
        self.window = window
        self.colors = colors

    def draw(self, path: str, selected: Optional[str], marked_count: int,
             clipboard_count: int, mode: str, message: str = ""):
        """Draw the status bar."""
        if not self.window:
            return

        self.window.clear()
        height, width = self.window.getmaxyx()

        if height < 2 or width < 20:
            return

        # Line 1: Current path and file info
        try:
            path_display = self._truncate_text(path, width // 2)
            self.window.addstr(0, 0, f" 📂 {path_display}", 
                             self.colors.get("status_path") | curses.A_BOLD)

            # File info on the right
            if selected:
                info = self._get_file_info(selected)
                info_x = max(0, width - len(info) - 1)
                self.window.addstr(0, info_x, info, self.colors.get("status_info"))
        except:
            pass

        # Line 2: Mode, counts, and message
        try:
            if message:
                msg_color = self.colors.get("status_message")
                self.window.addstr(1, 0, f" 💬 {message[:width-4]}", msg_color | curses.A_BOLD)
            else:
                mode_text = f" [{mode}]"
                counts = []
                if marked_count > 0:
                    counts.append(f"Marked: {marked_count}")
                if clipboard_count > 0:
                    counts.append(f"Clipboard: {clipboard_count}")
                
                counts_text = " | ".join(counts) if counts else "Ready"
                status_line = f" {mode_text}  {counts_text}"
                
                self.window.addstr(1, 0, status_line[:width-1], 
                                 self.colors.get("status_mode"))

                # Help hint on right
                hint = "Press H for help"
                hint_x = max(0, width - len(hint) - 1)
                self.window.addstr(1, hint_x, hint, self.colors.get("status_hint"))
        except:
            pass

        self.window.refresh()

    def _get_file_info(self, filepath: str) -> str:
        """Get formatted file information."""
        try:
            if os.path.isdir(filepath):
                items = len(os.listdir(filepath))
                return f"📁 {items} items"
            else:
                size = os.path.getsize(filepath)
                return f"📄 {self._format_size(size)}"
        except:
            return ""

    def _format_size(self, size: int) -> str:
        """Format file size."""
        for unit in ['B', 'K', 'M', 'G']:
            if size < 1024:
                return f"{size:.1f}{unit}" if unit != 'B' else f"{size}{unit}"
            size /= 1024
        return f"{size:.1f}T"

    def _truncate_text(self, text: str, max_len: int) -> str:
        """Truncate text to fit."""
        if len(text) <= max_len:
            return text
        return "..." + text[-(max_len - 3):]

    def resize(self, height: int, width: int):
        """Resize the status bar window."""
        if self.window:
            self.window.resize(height, width)
