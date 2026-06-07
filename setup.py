#!/usr/bin/env python3
"""
🦞 FilePilot-TUI Setup Script
安装脚本 - 支持pip安装
"""

from setuptools import setup, find_packages
from pathlib import Path

# Read README
readme_path = Path(__file__).parent / "README.md"
long_description = readme_path.read_text(encoding="utf-8") if readme_path.exists() else ""

setup(
    name="filepilot-tui",
    version="1.0.0",
    author="FilePilot Team",
    author_email="filepilot@example.com",
    description="🦞 Lightweight Terminal File Manager with AI Intelligence - 轻量级终端文件管理器",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/gitstq/filepilot-tui",
    packages=find_packages(where="src"),
    package_dir={"": "src"},
    classifiers=[
        "Development Status :: 4 - Beta",
        "Environment :: Console :: Curses",
        "Intended Audience :: Developers",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
        "Topic :: System :: Filesystems",
        "Topic :: Utilities",
    ],
    python_requires=">=3.8",
    entry_points={
        "console_scripts": [
            "filepilot=filepilot.main:main",
            "fp=filepilot.main:main",
        ],
    },
    keywords="terminal file-manager tui cli file-browser python curses",
    project_urls={
        "Bug Reports": "https://github.com/gitstq/filepilot-tui/issues",
        "Source": "https://github.com/gitstq/filepilot-tui",
    },
)
