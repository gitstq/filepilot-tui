#!/usr/bin/env python3
"""
🦞 FilePilot-TUI AI Analyzer
AI智能文件分析器 - 提供文件智能洞察
"""

import os
import json
import hashlib
from pathlib import Path
from typing import Dict, List, Optional, Any
from datetime import datetime


class AIAnalyzer:
    """AI-powered file analysis engine."""

    def __init__(self):
        self.analysis_cache: Dict[str, Dict] = {}
        self.supported_code_exts = {
            '.py', '.js', '.ts', '.java', '.go', '.rs', '.c', '.cpp', '.h',
            '.swift', '.kt', '.rb', '.php', '.sh', '.ps1', '.sql'
        }
        self.config_exts = {
            '.json', '.yaml', '.yml', '.toml', '.ini', '.xml', '.env'
        }
        self.doc_exts = {
            '.md', '.txt', '.rst', '.adoc'
        }

    def get_quick_info(self, filepath: str) -> str:
        """Get quick AI analysis of a file."""
        if not os.path.exists(filepath):
            return "❌ File not found"

        try:
            if os.path.isdir(filepath):
                return self._analyze_directory(filepath)
            else:
                return self._analyze_file(filepath)
        except Exception as e:
            return f"⚠️ Analysis error: {str(e)[:50]}"

    def _analyze_directory(self, dirpath: str) -> str:
        """Analyze directory structure."""
        try:
            items = os.listdir(dirpath)
            total_size = 0
            file_count = 0
            dir_count = 0
            ext_counts: Dict[str, int] = {}

            for item in items:
                full_path = os.path.join(dirpath, item)
                if os.path.isfile(full_path):
                    file_count += 1
                    total_size += os.path.getsize(full_path)
                    ext = os.path.splitext(item)[1].lower()
                    if ext:
                        ext_counts[ext] = ext_counts.get(ext, 0) + 1
                else:
                    dir_count += 1

            # Find most common extension
            top_ext = max(ext_counts.items(), key=lambda x: x[1])[0] if ext_counts else "none"
            
            # Determine project type
            project_type = self._detect_project_type(dirpath)

            lines = [
                f"🤖 AI Directory Analysis",
                f"📊 {file_count} files, {dir_count} dirs | Size: {self._format_size(total_size)}",
                f"🏷️  Top type: {top_ext} ({ext_counts.get(top_ext, 0)} files)"
            ]

            if project_type:
                lines.append(f"🔍 Detected: {project_type}")

            # Add smart suggestions
            if file_count > 100:
                lines.append("💡 Tip: Large directory - use search (/) to find files")
            if '.git' in items:
                lines.append("💡 Tip: Git repo - check status with :git")

            return "\n".join(lines)

        except PermissionError:
            return "🚫 Permission denied for directory analysis"
        except Exception as e:
            return f"⚠️ Directory analysis error: {str(e)[:50]}"

    def _analyze_file(self, filepath: str) -> str:
        """Analyze a single file."""
        try:
            stat = os.stat(filepath)
            ext = os.path.splitext(filepath)[1].lower()
            filename = os.path.basename(filepath)
            size = stat.st_size

            lines = [
                f"🤖 AI File Analysis: {filename}",
                f"📏 Size: {self._format_size(size)} | Modified: {self._format_time(stat.st_mtime)}"
            ]

            # Code file analysis
            if ext in self.supported_code_exts:
                analysis = self._analyze_code_file(filepath, ext)
                lines.extend(analysis)

            # Config file analysis
            elif ext in self.config_exts:
                analysis = self._analyze_config_file(filepath, ext)
                lines.extend(analysis)

            # Document analysis
            elif ext in self.doc_exts:
                analysis = self._analyze_document(filepath, ext)
                lines.extend(analysis)

            # Binary file
            elif size > 0:
                mime_type = self._detect_mime_type(filepath, ext)
                lines.append(f"📦 Type: {mime_type}")
                if size > 10 * 1024 * 1024:
                    lines.append("⚠️ Large file - may impact performance")

            # Empty file
            if size == 0:
                lines.append("⚠️ Empty file")

            # Add smart actions
            lines.append(self._suggest_actions(filepath, ext))

            return "\n".join(lines)

        except Exception as e:
            return f"⚠️ File analysis error: {str(e)[:50]}"

    def _analyze_code_file(self, filepath: str, ext: str) -> List[str]:
        """Analyze code file content."""
        lines = []
        try:
            with open(filepath, 'r', encoding='utf-8', errors='replace') as f:
                content = f.read()
                file_lines = content.split('\n')
                line_count = len(file_lines)
                char_count = len(content)

            lines.append(f"📝 Lines: {line_count} | Chars: {char_count}")

            # Count comments
            comment_count = self._count_comments(content, ext)
            if comment_count > 0:
                ratio = comment_count / line_count * 100 if line_count > 0 else 0
                lines.append(f"💬 Comments: {comment_count} ({ratio:.1f}%)")

            # Detect functions/classes
            func_count = self._count_functions(content, ext)
            if func_count > 0:
                lines.append(f"⚙️  Functions/Classes: ~{func_count}")

            # Detect imports/includes
            imports = self._extract_imports(content, ext)
            if imports:
                lines.append(f"📦 Imports: {', '.join(imports[:3])}")
                if len(imports) > 3:
                    lines.append(f"   ... and {len(imports) - 3} more")

            # Code quality hints
            if line_count > 500:
                lines.append("⚠️ Large file - consider refactoring")
            elif line_count == 0:
                lines.append("⚠️ Empty file")

            # Check for TODO/FIXME
            todo_count = content.upper().count('TODO') + content.upper().count('FIXME')
            if todo_count > 0:
                lines.append(f"🔍 Found {todo_count} TODO/FIXME markers")

        except Exception:
            pass

        return lines

    def _analyze_config_file(self, filepath: str, ext: str) -> List[str]:
        """Analyze configuration file."""
        lines = []
        try:
            with open(filepath, 'r', encoding='utf-8', errors='replace') as f:
                content = f.read()

            if ext == '.json':
                try:
                    data = json.loads(content)
                    if isinstance(data, dict):
                        lines.append(f"🔧 Keys: {len(data)}")
                        lines.append(f"   Top keys: {', '.join(list(data.keys())[:5])}")
                    elif isinstance(data, list):
                        lines.append(f"📋 Array with {len(data)} items")
                except json.JSONDecodeError:
                    lines.append("⚠️ Invalid JSON")

            elif ext in ['.yaml', '.yml']:
                lines.append("🔧 YAML Configuration")
                # Simple key detection
                keys = [line.split(':')[0].strip() for line in content.split('\n') 
                       if ':' in line and not line.strip().startswith('#')]
                if keys:
                    lines.append(f"   Top keys: {', '.join(keys[:5])}")

            elif ext == '.env':
                env_vars = [line.split('=')[0].strip() for line in content.split('\n')
                           if '=' in line and not line.strip().startswith('#')]
                lines.append(f"🔐 Environment variables: {len(env_vars)}")

        except Exception:
            pass

        return lines

    def _analyze_document(self, filepath: str, ext: str) -> List[str]:
        """Analyze document file."""
        lines = []
        try:
            with open(filepath, 'r', encoding='utf-8', errors='replace') as f:
                content = f.read()

            word_count = len(content.split())
            line_count = len(content.split('\n'))
            lines.append(f"📝 Words: {word_count} | Lines: {line_count}")

            if ext == '.md':
                # Count headers
                headers = [line for line in content.split('\n') if line.strip().startswith('#')]
                if headers:
                    lines.append(f"📌 Headers: {len(headers)}")

                # Count links
                link_count = content.count('](')
                if link_count > 0:
                    lines.append(f"🔗 Links: {link_count}")

                # Count code blocks
                code_blocks = content.count('```')
                if code_blocks > 0:
                    lines.append(f"💻 Code blocks: {code_blocks // 2}")

        except Exception:
            pass

        return lines

    def _detect_project_type(self, dirpath: str) -> Optional[str]:
        """Detect project type based on files."""
        files = set(os.listdir(dirpath))

        indicators = {
            'Python Project': {'requirements.txt', 'setup.py', 'pyproject.toml', 'Pipfile'},
            'Node.js Project': {'package.json', 'node_modules'},
            'Rust Project': {'Cargo.toml', 'Cargo.lock'},
            'Go Project': {'go.mod', 'go.sum'},
            'Java Project': {'pom.xml', 'build.gradle'},
            'Docker Project': {'Dockerfile', 'docker-compose.yml'},
            'Git Repository': {'.git'},
            'React App': {'src', 'public', 'package.json'},
            'Django Project': {'manage.py', 'settings.py'},
            'Flask App': {'app.py', 'wsgi.py'},
        }

        for project_type, indicators_set in indicators.items():
            if indicators_set & files:
                return project_type

        return None

    def _detect_mime_type(self, filepath: str, ext: str) -> str:
        """Detect MIME type from extension."""
        mime_types = {
            '.jpg': 'image/jpeg', '.jpeg': 'image/jpeg', '.png': 'image/png',
            '.gif': 'image/gif', '.bmp': 'image/bmp', '.svg': 'image/svg+xml',
            '.mp3': 'audio/mpeg', '.mp4': 'video/mp4', '.avi': 'video/x-msvideo',
            '.pdf': 'application/pdf', '.zip': 'application/zip',
            '.tar': 'application/x-tar', '.gz': 'application/gzip',
            '.exe': 'application/x-msdownload', '.dll': 'application/x-msdownload',
        }
        return mime_types.get(ext, 'application/octet-stream')

    def _count_comments(self, content: str, ext: str) -> int:
        """Count comment lines in code."""
        lines = content.split('\n')
        count = 0

        comment_starts = {
            '.py': '#', '.sh': '#', '.ps1': '#', '.rb': '#', '.yaml': '#',
            '.yml': '#', '.ini': ';', '.cfg': ';', '.toml': '#',
            '.js': '//', '.ts': '//', '.java': '//', '.go': '//',
            '.c': '//', '.cpp': '//', '.h': '//', '.swift': '//',
            '.kt': '//', '.php': '//', '.rs': '//', '.sql': '--'
        }

        start = comment_starts.get(ext, '#')
        for line in lines:
            stripped = line.strip()
            if stripped.startswith(start):
                count += 1

        return count

    def _count_functions(self, content: str, ext: str) -> int:
        """Estimate function/class count."""
        patterns = {
            '.py': ['def ', 'class '],
            '.js': ['function ', '=>', 'class '],
            '.ts': ['function ', '=>', 'class '],
            '.java': ['class ', 'void ', 'public ', 'private '],
            '.go': ['func '],
            '.rs': ['fn ', 'impl '],
            '.c': ['void ', 'int ', 'char ', 'float ', 'double '],
            '.cpp': ['void ', 'int ', 'class '],
        }

        patterns_list = patterns.get(ext, [])
        count = 0
        for pattern in patterns_list:
            count += content.count(pattern)

        return max(0, count // 2)  # Rough estimate

    def _extract_imports(self, content: str, ext: str) -> List[str]:
        """Extract import statements."""
        imports = []
        lines = content.split('\n')

        for line in lines:
            stripped = line.strip()
            if ext == '.py':
                if stripped.startswith('import ') or stripped.startswith('from '):
                    imports.append(stripped.split()[1].split('.')[0])
            elif ext in ['.js', '.ts']:
                if stripped.startswith('import ') or stripped.startswith('require('):
                    imports.append('module')
            elif ext == '.java':
                if stripped.startswith('import '):
                    imports.append(stripped.split()[1].split('.')[-1].rstrip(';'))
            elif ext == '.go':
                if stripped.startswith('import '):
                    imports.append('package')

        return list(set(imports))[:5]

    def _suggest_actions(self, filepath: str, ext: str) -> str:
        """Suggest actions based on file type."""
        suggestions = {
            '.py': "💡 Run: python {file}",
            '.js': "💡 Run: node {file}",
            '.sh': "💡 Run: bash {file}",
            '.md': "💡 View with markdown renderer",
            '.json': "💡 Validate JSON format",
            '.sql': "💡 Execute with database client",
        }
        return suggestions.get(ext, "💡 Press Enter to open")

    def _format_size(self, size: int) -> str:
        """Format file size."""
        for unit in ['B', 'K', 'M', 'G', 'T']:
            if size < 1024:
                return f"{size:.1f}{unit}" if unit != 'B' else f"{size}{unit}"
            size /= 1024
        return f"{size:.1f}P"

    def _format_time(self, timestamp: float) -> str:
        """Format timestamp."""
        return datetime.fromtimestamp(timestamp).strftime("%Y-%m-%d %H:%M")
