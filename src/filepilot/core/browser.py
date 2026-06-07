#!/usr/bin/env python3
"""
🦞 FilePilot-TUI File Browser Panel
文件浏览器面板 - 核心导航组件
"""

import os
import time
from pathlib import Path
from typing import List, Optional, Tuple
import curses

from filepilot.utils.colors import ColorScheme


class FileBrowser:
    """File browser panel for navigating directories."""

    def __init__(self, window, start_path: str, colors: ColorScheme):
        self.window = window
        self.colors = colors
        self.current_path = os.path.abspath(start_path)
        self.entries: List[Tuple[str, str, int, float]] = []  # name, path, size, mtime
        self.selected_idx = 0
        self.scroll_offset = 0
        self.show_hidden = False
        self.sort_mode = "name"
        self.sort_reverse = False
        self.search_results: List[int] = []
        self.search_idx = -1
        self._load_entries()

    def _load_entries(self):
        """Load directory entries."""
        self.entries = []
        try:
            items = os.listdir(self.current_path)
            if not self.show_hidden:
                items = [i for i in items if not i.startswith('.')]

            for item in items:
                full_path = os.path.join(self.current_path, item)
                try:
                    stat = os.stat(full_path)
                    size = stat.st_size if os.path.isfile(full_path) else -1
                    mtime = stat.st_mtime
                    self.entries.append((item, full_path, size, mtime))
                except (OSError, PermissionError):
                    continue

            self._sort_entries()
            self.selected_idx = 0
            self.scroll_offset = 0

        except PermissionError:
            self.entries = [("[Permission Denied]", "", 0, 0)]
        except Exception as e:
            self.entries = [(f"[Error: {str(e)[:30]}]", "", 0, 0)]

    def _sort_entries(self):
        """Sort entries based on current sort mode."""
        # Separate directories and files
        dirs = [e for e in self.entries if os.path.isdir(e[1])] if self.entries else []
        files = [e for e in self.entries if not os.path.isdir(e[1])] if self.entries else []

        if self.sort_mode == "name":
            dirs.sort(key=lambda x: x[0].lower(), reverse=self.sort_reverse)
            files.sort(key=lambda x: x[0].lower(), reverse=self.sort_reverse)
        elif self.sort_mode == "size":
            dirs.sort(key=lambda x: x[0].lower())
            files.sort(key=lambda x: x[2], reverse=not self.sort_reverse)
        elif self.sort_mode == "time":
            dirs.sort(key=lambda x: x[3], reverse=not self.sort_reverse)
            files.sort(key=lambda x: x[3], reverse=not self.sort_reverse)
        elif self.sort_mode == "type":
            dirs.sort(key=lambda x: x[0].lower())
            files.sort(key=lambda x: os.path.splitext(x[0])[1].lower(), reverse=self.sort_reverse)

        self.entries = dirs + files

    def draw(self):
        """Draw the file browser panel."""
        if not self.window:
            return

        self.window.clear()
        height, width = self.window.getmaxyx()

        if height < 3 or width < 10:
            return

        # Draw header with current path
        header = f" 📁 {self._truncate_path(self.current_path, width - 4)}"
        try:
            self.window.addstr(0, 0, header[:width-1], self.colors.get("header") | curses.A_BOLD)
            self.window.hline(1, 0, curses.ACS_HLINE, width)
        except:
            pass

        # Draw entries
        content_height = height - 2
        if content_height <= 0:
            return

        # Adjust scroll offset
        if self.selected_idx < self.scroll_offset:
            self.scroll_offset = self.selected_idx
        elif self.selected_idx >= self.scroll_offset + content_height:
            self.scroll_offset = self.selected_idx - content_height + 1

        for i in range(content_height):
            idx = self.scroll_offset + i
            if idx >= len(self.entries):
                break

            y = i + 2
            if y >= height:
                break

            entry = self.entries[idx]
            name, path, size, mtime = entry
            is_dir = os.path.isdir(path) if path else False
            is_selected = (idx == self.selected_idx)

            # Format display
            icon = "📂" if is_dir else self._get_file_icon(name)
            size_str = self._format_size(size) if size >= 0 else "<DIR>"
            time_str = time.strftime("%Y-%m-%d %H:%M", time.localtime(mtime)) if mtime else ""

            # Calculate columns
            name_width = width - 20
            if name_width < 10:
                name_width = 10

            display_name = name[:name_width]
            padding = " " * max(0, name_width - len(display_name))

            line = f" {icon} {display_name}{padding} {size_str:>8} {time_str}"
            line = line[:width - 1]

            # Apply colors
            color = self.colors.get("selected") if is_selected else self.colors.get("directory" if is_dir else "file")
            if is_selected:
                color |= curses.A_REVERSE

            try:
                self.window.addstr(y, 0, line, color)
            except:
                pass

        self.window.refresh()

    def _truncate_path(self, path: str, max_len: int) -> str:
        """Truncate path to fit width."""
        if len(path) <= max_len:
            return path
        return "..." + path[-(max_len - 3):]

    def _get_file_icon(self, filename: str) -> str:
        """Get icon based on file extension."""
        ext = os.path.splitext(filename)[1].lower()
        icons = {
            '.py': '🐍', '.js': '📜', '.ts': '📘', '.java': '☕',
            '.go': '🐹', '.rs': '🦀', '.c': '🔧', '.cpp': '🔧',
            '.h': '📋', '.md': '📝', '.txt': '📄', '.json': '📊',
            '.yaml': '⚙️', '.yml': '⚙️', '.toml': '⚙️', '.ini': '⚙️',
            '.html': '🌐', '.css': '🎨', '.sql': '🗄️', '.sh': '🔨',
            '.zip': '📦', '.tar': '📦', '.gz': '📦', '.rar': '📦',
            '.jpg': '🖼️', '.jpeg': '🖼️', '.png': '🖼️', '.gif': '🖼️',
            '.mp3': '🎵', '.mp4': '🎬', '.pdf': '📕', '.doc': '📘',
            '.xls': '📗', '.ppt': '📙', '.exe': '⚡', '.dll': '🔌',
        }
        return icons.get(ext, '📄')

    def _format_size(self, size: int) -> str:
        """Format file size in human-readable format."""
        if size < 0:
            return "<DIR>"
        for unit in ['B', 'K', 'M', 'G', 'T']:
            if size < 1024:
                return f"{size:.1f}{unit}" if unit != 'B' else f"{size}{unit}"
            size /= 1024
        return f"{size:.1f}P"

    def move_up(self):
        """Move selection up."""
        if self.selected_idx > 0:
            self.selected_idx -= 1

    def move_down(self):
        """Move selection down."""
        if self.selected_idx < len(self.entries) - 1:
            self.selected_idx += 1

    def go_top(self):
        """Go to first entry."""
        self.selected_idx = 0
        self.scroll_offset = 0

    def go_bottom(self):
        """Go to last entry."""
        self.selected_idx = max(0, len(self.entries) - 1)

    def get_selected(self) -> Optional[str]:
        """Get currently selected file path."""
        if 0 <= self.selected_idx < len(self.entries):
            return self.entries[self.selected_idx][1]
        return None

    def set_path(self, path: str):
        """Set current directory path."""
        if os.path.isdir(path):
            self.current_path = os.path.abspath(path)
            self._load_entries()

    def toggle_hidden(self):
        """Toggle hidden files visibility."""
        self.show_hidden = not self.show_hidden
        self._load_entries()

    def set_sort(self, mode: str, reverse: bool = False):
        """Set sort mode."""
        self.sort_mode = mode
        self.sort_reverse = reverse
        self._sort_entries()

    def search(self, query: str):
        """Search for files matching query."""
        self.search_results = []
        query_lower = query.lower()
        for i, entry in enumerate(self.entries):
            if query_lower in entry[0].lower():
                self.search_results.append(i)

        if self.search_results:
            self.search_idx = 0
            self.selected_idx = self.search_results[0]

    def refresh(self):
        """Refresh directory contents."""
        self._load_entries()

    def resize(self, height: int, width: int):
        """Resize the browser window."""
        if self.window:
            self.window.resize(height, width)
