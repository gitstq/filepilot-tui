#!/usr/bin/env python3
"""
🦞 FilePilot-TUI Main Entry Point
轻量级终端文件管理器主入口
"""

import sys
import os

# Add parent directory to path for imports
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from filepilot.core.app import FilePilotApp


def main():
    """Main entry point for FilePilot-TUI."""
    app = FilePilotApp()
    app.run()


if __name__ == "__main__":
    main()
