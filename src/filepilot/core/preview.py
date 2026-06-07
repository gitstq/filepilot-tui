#!/usr/bin/env python3
"""
🦞 FilePilot-TUI Preview Panel
文件预览面板 - 支持多种文件类型预览
"""

import os
import json
import curses
from typing import Optional
from pathlib import Path

from filepilot.utils.colors import ColorScheme


class PreviewPanel:
    """Preview panel for displaying file contents."""

    def __init__(self, window, colors: ColorScheme):
        self.window = window
        self.colors = colors
        self.current_file: Optional[str] = None
        self.content_lines: list = []
        self.scroll_offset = 0

    def set_file(self, filepath: str):
        """Set file to preview."""
        if filepath == self.current_file:
            return

        self.current_file = filepath
        self.scroll_offset = 0
        self._load_content()

    def _load_content(self):
        """Load file content for preview."""
        self.content_lines = []

        if not self.current_file or not os.path.exists(self.current_file):
            self.content_lines = ["No file selected"]
            return

        if os.path.isdir(self.current_file):
            self._load_directory_preview()
            return

        ext = os.path.splitext(self.current_file)[1].lower()
        file_size = os.path.getsize(self.current_file)

        # Don't preview files larger than 1MB
        if file_size > 1024 * 1024:
            self.content_lines = [
                f"📦 File too large to preview",
                f"Size: {self._format_size(file_size)}",
                f"Use external tools to view this file."
            ]
            return

        # Try to load based on file type
        try:
            if ext in ['.txt', '.md', '.py', '.js', '.ts', '.java', '.c', '.cpp',
                      '.h', '.go', '.rs', '.sh', '.yaml', '.yml', '.json', '.xml',
                      '.html', '.css', '.sql', '.ini', '.toml', '.cfg', '.log']:
                self._load_text_file()
            elif ext in ['.json']:
                self._load_json_file()
            else:
                self._load_binary_info()
        except Exception as e:
            self.content_lines = [f"Error loading file: {str(e)[:100]}"]

    def _load_directory_preview(self):
        """Load directory listing preview."""
        try:
            items = os.listdir(self.current_file)
            self.content_lines = [f"📁 Directory: {os.path.basename(self.current_file)}", ""]
            self.content_lines.append(f"Items: {len(items)}")
            self.content_lines.append(f"Path: {self.current_file}")
            self.content_lines.append("")

            # Show first 20 items
            for i, item in enumerate(items[:20]):
                full_path = os.path.join(self.current_file, item)
                is_dir = os.path.isdir(full_path)
                icon = "📂" if is_dir else "📄"
                self.content_lines.append(f" {icon} {item}")

            if len(items) > 20:
                self.content_lines.append(f"... and {len(items) - 20} more items")

        except PermissionError:
            self.content_lines = ["Permission Denied"]
        except Exception as e:
            self.content_lines = [f"Error: {str(e)[:100]}"]

    def _load_text_file(self):
        """Load text file content."""
        try:
            with open(self.current_file, 'r', encoding='utf-8', errors='replace') as f:
                lines = f.readlines()

            # Get file info
            stat = os.stat(self.current_file)
            self.content_lines = [
                f"📄 {os.path.basename(self.current_file)}",
                f"Size: {self._format_size(stat.st_size)} | Lines: {len(lines)}",
                "─" * 40
            ]

            # Add content with line numbers
            for i, line in enumerate(lines[:200]):  # Limit to 200 lines
                line = line.rstrip('\n\r')
                line_num = str(i + 1).rjust(4)
                self.content_lines.append(f"{line_num}│ {line}")

            if len(lines) > 200:
                self.content_lines.append(f"... ({len(lines) - 200} more lines)")

        except Exception as e:
            self.content_lines = [f"Error reading file: {str(e)[:100]}"]

    def _load_json_file(self):
        """Load and format JSON file."""
        try:
            with open(self.current_file, 'r', encoding='utf-8') as f:
                data = json.load(f)

            formatted = json.dumps(data, indent=2, ensure_ascii=False)
            lines = formatted.split('\n')

            stat = os.stat(self.current_file)
            self.content_lines = [
                f"📊 JSON: {os.path.basename(self.current_file)}",
                f"Size: {self._format_size(stat.st_size)}",
                "─" * 40
            ]

            for line in lines[:200]:
                self.content_lines.append(line)

            if len(lines) > 200:
                self.content_lines.append(f"... ({len(lines) - 200} more lines)")

        except json.JSONDecodeError:
            # Fall back to text preview if JSON is invalid
            self._load_text_file()
        except Exception as e:
            self.content_lines = [f"Error reading JSON: {str(e)[:100]}"]

    def _load_binary_info(self):
        """Show info for binary files."""
        try:
            stat = os.stat(self.current_file)
            ext = os.path.splitext(self.current_file)[1].lower()

            self.content_lines = [
                f"📦 Binary File: {os.path.basename(self.current_file)}",
                f"Extension: {ext or 'none'}",
                f"Size: {self._format_size(stat.st_size)}",
                f"Modified: {self._format_time(stat.st_mtime)}",
                "",
                "This is a binary file.",
                "Preview is not available.",
                "Press Enter to open with default application."
            ]
        except Exception as e:
            self.content_lines = [f"Error: {str(e)[:100]}"]

    def draw(self):
        """Draw the preview panel."""
        if not self.window:
            return

        self.window.clear()
        height, width = self.window.getmaxyx()

        if height < 3 or width < 10:
            return

        # Draw content
        for i in range(height):
            idx = self.scroll_offset + i
            if idx >= len(self.content_lines):
                break

            line = self.content_lines[idx]
            if len(line) > width - 1:
                line = line[:width - 1]

            # Apply syntax highlighting for code files
            color = self._get_line_color(line, idx)

            try:
                self.window.addstr(i, 0, line, color)
            except:
                pass

        self.window.refresh()

    def _get_line_color(self, line: str, line_idx: int) -> int:
        """Get color for a line based on content."""
        if line_idx == 0:
            return self.colors.get("preview_header") | curses.A_BOLD
        elif line_idx == 1:
            return self.colors.get("preview_info")
        elif "─" in line:
            return self.colors.get("border")
        elif line.startswith("..."):
            return self.colors.get("preview_info")
        else:
            return self.colors.get("preview_text")

    def scroll_up(self):
        """Scroll preview up."""
        if self.scroll_offset > 0:
            self.scroll_offset -= 1

    def scroll_down(self):
        """Scroll preview down."""
        if self.scroll_offset < len(self.content_lines) - 1:
            self.scroll_offset += 1

    def resize(self, height: int, width: int):
        """Resize the preview window."""
        if self.window:
            self.window.resize(height, width)

    def _format_size(self, size: int) -> str:
        """Format file size."""
        for unit in ['B', 'K', 'M', 'G', 'T']:
            if size < 1024:
                return f"{size:.1f}{unit}" if unit != 'B' else f"{size}{unit}"
            size /= 1024
        return f"{size:.1f}P"

    def _format_time(self, timestamp: float) -> str:
        """Format timestamp."""
        import time
        return time.strftime("%Y-%m-%d %H:%M:%S", time.localtime(timestamp))
