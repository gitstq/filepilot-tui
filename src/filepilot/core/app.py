#!/usr/bin/env python3
"""
🦞 FilePilot-TUI Core Application
核心应用控制器，管理TUI界面与事件循环
"""

import os
import sys
import curses
import threading
import time
from pathlib import Path
from typing import Optional, List, Dict, Any, Callable

from filepilot.core.browser import FileBrowser
from filepilot.core.preview import PreviewPanel
from filepilot.core.statusbar import StatusBar
from filepilot.core.ai_analyzer import AIAnalyzer
from filepilot.utils.config import Config
from filepilot.utils.colors import ColorScheme


class FilePilotApp:
    """Main application class for FilePilot-TUI."""

    def __init__(self):
        self.config = Config()
        self.colors = ColorScheme()
        self.browser: Optional[FileBrowser] = None
        self.preview: Optional[PreviewPanel] = None
        self.statusbar: Optional[StatusBar] = None
        self.ai_analyzer: Optional[AIAnalyzer] = None
        self.stdscr = None
        self.running = False
        self.show_preview = True
        self.show_ai_panel = False
        self.ai_panel_height = 8
        self.message = ""
        self.message_time = 0
        self.clipboard: List[str] = []
        self.clipboard_action = ""  # 'copy' or 'cut'
        self.search_mode = False
        self.search_query = ""
        self.command_mode = False
        self.command_buffer = ""
        self.sort_mode = "name"  # name, size, time, type
        self.sort_reverse = False
        self.marked_files: set = set()
        self.history: List[str] = []
        self.history_index = -1

    def run(self):
        """Run the application with curses wrapper."""
        curses.wrapper(self._main_loop)

    def _main_loop(self, stdscr):
        """Main curses event loop."""
        self.stdscr = stdscr
        self._init_curses()
        self._init_components()
        self.running = True

        # Initial draw
        self._draw()

        while self.running:
            try:
                key = self.stdscr.getch()
                if key == -1:
                    continue

                if self.search_mode:
                    self._handle_search_input(key)
                elif self.command_mode:
                    self._handle_command_input(key)
                else:
                    self._handle_normal_input(key)

                self._draw()

            except KeyboardInterrupt:
                self.running = False
            except Exception as e:
                self._show_message(f"Error: {str(e)[:50]}")

    def _init_curses(self):
        """Initialize curses settings."""
        curses.curs_set(0)  # Hide cursor
        self.stdscr.timeout(100)  # Non-blocking input with 100ms timeout
        self.stdscr.keypad(True)
        self.colors.init_colors()

    def _init_components(self):
        """Initialize UI components."""
        height, width = self.stdscr.getmaxyx()

        # Calculate panel dimensions
        if self.show_preview:
            browser_width = int(width * 0.55)
            preview_width = width - browser_width - 1
        else:
            browser_width = width
            preview_width = 0

        browser_height = height - 2 - (self.ai_panel_height if self.show_ai_panel else 0)
        preview_height = browser_height

        # Initialize components
        self.browser = FileBrowser(
            self.stdscr.subwin(browser_height, browser_width, 0, 0),
            self.config.start_path,
            self.colors
        )

        if self.show_preview:
            self.preview = PreviewPanel(
                self.stdscr.subwin(preview_height, preview_width, 0, browser_width + 1),
                self.colors
            )

        status_y = height - 2 - (self.ai_panel_height if self.show_ai_panel else 0)
        self.statusbar = StatusBar(
            self.stdscr.subwin(2, width, status_y, 0),
            self.colors
        )

        self.ai_analyzer = AIAnalyzer()

    def _draw(self):
        """Draw all UI components."""
        if not self.stdscr:
            return

        self.stdscr.clear()
        height, width = self.stdscr.getmaxyx()

        # Recalculate dimensions on resize
        if self.show_preview:
            browser_width = int(width * 0.55)
            preview_width = width - browser_width - 1
        else:
            browser_width = width
            preview_width = 0

        browser_height = height - 2 - (self.ai_panel_height if self.show_ai_panel else 0)
        preview_height = browser_height
        status_y = height - 2 - (self.ai_panel_height if self.show_ai_panel else 0)

        # Resize and draw browser
        if self.browser:
            self.browser.resize(browser_height, browser_width)
            self.browser.draw()

        # Draw preview panel
        if self.show_preview and self.preview:
            self.preview.resize(preview_height, preview_width)
            selected = self.browser.get_selected()
            if selected:
                self.preview.set_file(selected)
            self.preview.draw()

            # Draw vertical separator
            for y in range(browser_height):
                try:
                    self.stdscr.addch(y, browser_width, curses.ACS_VLINE, self.colors.get("border"))
                except:
                    pass

        # Draw AI panel
        if self.show_ai_panel:
            ai_y = status_y + 2
            self._draw_ai_panel(ai_y, width)

        # Draw status bar
        if self.statusbar:
            self.statusbar.resize(2, width)
            self.statusbar.draw(
                path=self.browser.current_path if self.browser else "",
                selected=self.browser.get_selected() if self.browser else None,
                marked_count=len(self.marked_files),
                clipboard_count=len(self.clipboard),
                mode=self._get_mode_text(),
                message=self.message if time.time() - self.message_time < 3 else ""
            )

        self.stdscr.refresh()

    def _draw_ai_panel(self, y: int, width: int):
        """Draw AI analysis panel."""
        try:
            # Draw border
            self.stdscr.hline(y, 0, curses.ACS_HLINE, width)
            self.stdscr.addch(y, 0, curses.ACS_LTEE)
            self.stdscr.addch(y, width - 1, curses.ACS_RTEE)

            # Draw AI content
            selected = self.browser.get_selected() if self.browser else None
            if selected and self.ai_analyzer:
                info = self.ai_analyzer.get_quick_info(selected)
                lines = info.split('\n')[:self.ai_panel_height - 1]
                for i, line in enumerate(lines):
                    if y + 1 + i < self.stdscr.getmaxyx()[0]:
                        truncated = line[:width - 2]
                        self.stdscr.addstr(y + 1 + i, 1, truncated, self.colors.get("ai_text"))
            else:
                msg = " 🤖 AI Panel - Select a file for intelligent analysis"
                self.stdscr.addstr(y + 1, 1, msg[:width - 2], self.colors.get("ai_text"))
        except:
            pass

    def _get_mode_text(self) -> str:
        """Get current mode display text."""
        if self.search_mode:
            return f"SEARCH: {self.search_query}"
        elif self.command_mode:
            return f"COMMAND: {self.command_buffer}"
        elif self.clipboard:
            return f"CLIPBOARD: {len(self.clipboard)} items ({self.clipboard_action})"
        return "NORMAL"

    def _handle_normal_input(self, key: int):
        """Handle normal mode key input."""
        if key == ord('q') or key == 27:  # q or ESC
            self.running = False

        elif key == curses.KEY_UP or key == ord('k'):
            if self.browser:
                self.browser.move_up()

        elif key == curses.KEY_DOWN or key == ord('j'):
            if self.browser:
                self.browser.move_down()

        elif key == curses.KEY_LEFT or key == ord('h'):
            self._go_back()

        elif key == curses.KEY_RIGHT or key == ord('l'):
            self._go_forward()

        elif key == ord('\n') or key == ord(' '):
            self._open_selected()

        elif key == ord('g'):
            if self.browser:
                self.browser.go_top()

        elif key == ord('G'):
            if self.browser:
                self.browser.go_bottom()

        elif key == ord('d'):
            self._toggle_preview()

        elif key == ord('a'):
            self._toggle_ai_panel()

        elif key == ord('/'):
            self.search_mode = True
            self.search_query = ""

        elif key == ord(':'):
            self.command_mode = True
            self.command_buffer = ""

        elif key == ord('m'):
            self._mark_file()

        elif key == ord('y'):
            self._copy_to_clipboard()

        elif key == ord('x'):
            self._cut_to_clipboard()

        elif key == ord('p'):
            self._paste_from_clipboard()

        elif key == ord('D'):
            self._delete_selected()

        elif key == ord('r'):
            self._rename_selected()

        elif key == ord('n'):
            self._create_new_file()

        elif key == ord('N'):
            self._create_new_folder()

        elif key == ord('s'):
            self._cycle_sort()

        elif key == ord('R'):
            if self.browser:
                self.browser.refresh()

        elif key == ord('H'):
            self._show_help()

        elif key == ord('~'):
            self._go_home()

        elif key == ord('.'):
            if self.browser:
                self.browser.toggle_hidden()

    def _handle_search_input(self, key: int):
        """Handle search mode input."""
        if key == 27:  # ESC
            self.search_mode = False
            self.search_query = ""
        elif key == ord('\n'):
            self.search_mode = False
            if self.browser and self.search_query:
                self.browser.search(self.search_query)
        elif key == curses.KEY_BACKSPACE or key == 127:
            self.search_query = self.search_query[:-1]
        elif 32 <= key <= 126:
            self.search_query += chr(key)

    def _handle_command_input(self, key: int):
        """Handle command mode input."""
        if key == 27:  # ESC
            self.command_mode = False
            self.command_buffer = ""
        elif key == ord('\n'):
            self.command_mode = False
            self._execute_command(self.command_buffer)
            self.command_buffer = ""
        elif key == curses.KEY_BACKSPACE or key == 127:
            self.command_buffer = self.command_buffer[:-1]
        elif 32 <= key <= 126:
            self.command_buffer += chr(key)

    def _go_back(self):
        """Navigate to parent directory."""
        if self.browser:
            current = Path(self.browser.current_path)
            parent = current.parent
            if parent != current:
                self.browser.set_path(str(parent))
                self._add_to_history(str(parent))

    def _go_forward(self):
        """Navigate into selected directory."""
        if self.browser:
            selected = self.browser.get_selected()
            if selected and os.path.isdir(selected):
                self.browser.set_path(selected)
                self._add_to_history(selected)

    def _open_selected(self):
        """Open selected file or enter directory."""
        if self.browser:
            selected = self.browser.get_selected()
            if selected:
                if os.path.isdir(selected):
                    self.browser.set_path(selected)
                    self._add_to_history(selected)
                else:
                    self._open_file(selected)

    def _open_file(self, filepath: str):
        """Open file with default application."""
        try:
            import subprocess
            if sys.platform == 'darwin':
                subprocess.run(['open', filepath], check=True)
            elif sys.platform == 'win32':
                os.startfile(filepath)
            else:
                subprocess.run(['xdg-open', filepath], check=True)
            self._show_message(f"Opened: {os.path.basename(filepath)}")
        except Exception as e:
            self._show_message(f"Cannot open: {str(e)[:40]}")

    def _go_home(self):
        """Navigate to home directory."""
        if self.browser:
            home = str(Path.home())
            self.browser.set_path(home)
            self._add_to_history(home)

    def _add_to_history(self, path: str):
        """Add path to navigation history."""
        if self.history_index < len(self.history) - 1:
            self.history = self.history[:self.history_index + 1]
        self.history.append(path)
        self.history_index = len(self.history) - 1

    def _toggle_preview(self):
        """Toggle preview panel visibility."""
        self.show_preview = not self.show_preview
        self._init_components()

    def _toggle_ai_panel(self):
        """Toggle AI panel visibility."""
        self.show_ai_panel = not self.show_ai_panel
        self._init_components()

    def _mark_file(self):
        """Mark/unmark selected file."""
        if self.browser:
            selected = self.browser.get_selected()
            if selected:
                if selected in self.marked_files:
                    self.marked_files.remove(selected)
                    self._show_message(f"Unmarked: {os.path.basename(selected)}")
                else:
                    self.marked_files.add(selected)
                    self._show_message(f"Marked: {os.path.basename(selected)}")

    def _copy_to_clipboard(self):
        """Copy marked or selected files to clipboard."""
        if self.marked_files:
            self.clipboard = list(self.marked_files)
            self.clipboard_action = "copy"
            self._show_message(f"Copied {len(self.clipboard)} items")
        elif self.browser:
            selected = self.browser.get_selected()
            if selected:
                self.clipboard = [selected]
                self.clipboard_action = "copy"
                self._show_message(f"Copied: {os.path.basename(selected)}")

    def _cut_to_clipboard(self):
        """Cut marked or selected files to clipboard."""
        if self.marked_files:
            self.clipboard = list(self.marked_files)
            self.clipboard_action = "cut"
            self._show_message(f"Cut {len(self.clipboard)} items")
        elif self.browser:
            selected = self.browser.get_selected()
            if selected:
                self.clipboard = [selected]
                self.clipboard_action = "cut"
                self._show_message(f"Cut: {os.path.basename(selected)}")

    def _paste_from_clipboard(self):
        """Paste files from clipboard."""
        if not self.clipboard:
            self._show_message("Clipboard is empty")
            return

        import shutil
        current_dir = self.browser.current_path if self.browser else os.getcwd()

        for src in self.clipboard:
            try:
                dst = os.path.join(current_dir, os.path.basename(src))
                if os.path.exists(dst):
                    self._show_message(f"Exists: {os.path.basename(dst)}")
                    continue

                if self.clipboard_action == "copy":
                    if os.path.isdir(src):
                        shutil.copytree(src, dst)
                    else:
                        shutil.copy2(src, dst)
                else:  # cut
                    shutil.move(src, dst)

            except Exception as e:
                self._show_message(f"Paste error: {str(e)[:40]}")
                return

        self._show_message(f"Pasted {len(self.clipboard)} items")
        if self.clipboard_action == "cut":
            self.clipboard = []
        if self.browser:
            self.browser.refresh()

    def _delete_selected(self):
        """Delete selected or marked files."""
        import shutil
        targets = list(self.marked_files) if self.marked_files else []
        if not targets and self.browser:
            selected = self.browser.get_selected()
            if selected:
                targets = [selected]

        for target in targets:
            try:
                if os.path.isdir(target):
                    shutil.rmtree(target)
                else:
                    os.remove(target)
                if target in self.marked_files:
                    self.marked_files.remove(target)
            except Exception as e:
                self._show_message(f"Delete error: {str(e)[:40]}")
                return

        self._show_message(f"Deleted {len(targets)} items")
        if self.browser:
            self.browser.refresh()

    def _rename_selected(self):
        """Rename selected file."""
        # Simple rename - in full implementation would show input dialog
        self._show_message("Rename: Press :rename <new_name>")

    def _create_new_file(self):
        """Create new file."""
        self._show_message("New file: Press :touch <filename>")

    def _create_new_folder(self):
        """Create new folder."""
        self._show_message("New folder: Press :mkdir <dirname>")

    def _cycle_sort(self):
        """Cycle through sort modes."""
        sorts = ["name", "size", "time", "type"]
        idx = sorts.index(self.sort_mode)
        self.sort_mode = sorts[(idx + 1) % len(sorts)]
        if self.browser:
            self.browser.set_sort(self.sort_mode, self.sort_reverse)
        self._show_message(f"Sort by: {self.sort_mode}")

    def _execute_command(self, command: str):
        """Execute a command."""
        parts = command.strip().split()
        if not parts:
            return

        cmd = parts[0].lower()
        args = parts[1:]

        if cmd == "quit" or cmd == "q":
            self.running = False
        elif cmd == "home":
            self._go_home()
        elif cmd == "refresh" or cmd == "r":
            if self.browser:
                self.browser.refresh()
        elif cmd == "hidden":
            if self.browser:
                self.browser.toggle_hidden()
        elif cmd == "sort" and args:
            self.sort_mode = args[0]
            if self.browser:
                self.browser.set_sort(self.sort_mode, self.sort_reverse)
        elif cmd == "touch" and args:
            self._create_file(args[0])
        elif cmd == "mkdir" and args:
            self._create_directory(args[0])
        elif cmd == "rename" and len(args) >= 1:
            self._do_rename(args[0])
        elif cmd == "goto" and args:
            path = os.path.expanduser(args[0])
            if os.path.exists(path):
                self.browser.set_path(path)
        else:
            self._show_message(f"Unknown command: {cmd}")

    def _create_file(self, filename: str):
        """Create a new empty file."""
        try:
            current_dir = self.browser.current_path if self.browser else os.getcwd()
            filepath = os.path.join(current_dir, filename)
            Path(filepath).touch()
            self._show_message(f"Created: {filename}")
            if self.browser:
                self.browser.refresh()
        except Exception as e:
            self._show_message(f"Create error: {str(e)[:40]}")

    def _create_directory(self, dirname: str):
        """Create a new directory."""
        try:
            current_dir = self.browser.current_path if self.browser else os.getcwd()
            dirpath = os.path.join(current_dir, dirname)
            os.makedirs(dirpath, exist_ok=True)
            self._show_message(f"Created: {dirname}/")
            if self.browser:
                self.browser.refresh()
        except Exception as e:
            self._show_message(f"Create error: {str(e)[:40]}")

    def _do_rename(self, new_name: str):
        """Perform rename operation."""
        if self.browser:
            selected = self.browser.get_selected()
            if selected:
                try:
                    parent = os.path.dirname(selected)
                    new_path = os.path.join(parent, new_name)
                    os.rename(selected, new_path)
                    self._show_message(f"Renamed to: {new_name}")
                    self.browser.refresh()
                except Exception as e:
                    self._show_message(f"Rename error: {str(e)[:40]}")

    def _show_message(self, msg: str):
        """Show a temporary message."""
        self.message = msg
        self.message_time = time.time()

    def _show_help(self):
        """Show help message."""
        help_text = """
FilePilot-TUI Key Bindings:
  j/k or ↑/↓  - Navigate up/down
  h/l or ←/→  - Go back/forward
  Enter/Space - Open file/enter directory
  g/G         - Go to top/bottom
  d           - Toggle preview panel
  a           - Toggle AI panel
  /           - Search files
  :           - Command mode
  m           - Mark/unmark file
  y           - Copy to clipboard
  x           - Cut to clipboard
  p           - Paste from clipboard
  D           - Delete selected/marked
  r           - Rename file
  n           - New file
  N           - New folder
  s           - Cycle sort mode
  R           - Refresh
  H           - Show help
  ~           - Go to home
  .           - Toggle hidden files
  q/ESC       - Quit
        """
        self._show_message("Press any key to close help")
        # In a full implementation, this would show a modal dialog
