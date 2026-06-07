#!/usr/bin/env python3
"""
🦞 FilePilot-TUI Configuration Manager
配置管理器 - 管理用户设置和偏好
"""

import os
import json
from pathlib import Path
from typing import Dict, Any, Optional


class Config:
    """Configuration manager for FilePilot-TUI."""

    DEFAULT_CONFIG = {
        "start_path": os.getcwd(),
        "show_hidden": False,
        "show_preview": True,
        "show_ai_panel": False,
        "ai_panel_height": 8,
        "sort_mode": "name",
        "sort_reverse": False,
        "theme": "default",
        "preview_max_size": 1048576,  # 1MB
        "editor": os.environ.get("EDITOR", "vim"),
        "terminal": os.environ.get("TERMINAL", "xterm"),
        "key_bindings": {
            "quit": ["q", "esc"],
            "up": ["up", "k"],
            "down": ["down", "j"],
            "left": ["left", "h"],
            "right": ["right", "l"],
            "open": ["enter", "space"],
            "top": ["g"],
            "bottom": ["G"],
            "preview": ["d"],
            "ai_panel": ["a"],
            "search": ["/"],
            "command": [":"],
            "mark": ["m"],
            "copy": ["y"],
            "cut": ["x"],
            "paste": ["p"],
            "delete": ["D"],
            "rename": ["r"],
            "new_file": ["n"],
            "new_folder": ["N"],
            "sort": ["s"],
            "refresh": ["R"],
            "help": ["H"],
            "home": ["~"],
            "toggle_hidden": ["."]
        }
    }

    def __init__(self):
        self.config_dir = Path.home() / ".config" / "filepilot"
        self.config_file = self.config_dir / "config.json"
        self.config = self._load_config()

    def _load_config(self) -> Dict[str, Any]:
        """Load configuration from file or create default."""
        if self.config_file.exists():
            try:
                with open(self.config_file, 'r', encoding='utf-8') as f:
                    config = json.load(f)
                # Merge with defaults for any missing keys
                merged = self.DEFAULT_CONFIG.copy()
                merged.update(config)
                return merged
            except (json.JSONDecodeError, IOError):
                return self.DEFAULT_CONFIG.copy()
        return self.DEFAULT_CONFIG.copy()

    def save_config(self):
        """Save current configuration to file."""
        try:
            self.config_dir.mkdir(parents=True, exist_ok=True)
            with open(self.config_file, 'w', encoding='utf-8') as f:
                json.dump(self.config, f, indent=2, ensure_ascii=False)
        except IOError:
            pass

    def get(self, key: str, default: Any = None) -> Any:
        """Get configuration value."""
        return self.config.get(key, default)

    def set(self, key: str, value: Any):
        """Set configuration value."""
        self.config[key] = value
        self.save_config()

    @property
    def start_path(self) -> str:
        """Get starting path."""
        path = self.get("start_path", os.getcwd())
        return path if os.path.exists(path) else os.getcwd()

    @property
    def editor(self) -> str:
        """Get preferred editor."""
        return self.get("editor", "vim")

    @property
    def theme(self) -> str:
        """Get color theme."""
        return self.get("theme", "default")
