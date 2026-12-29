import os
from pathlib import Path

class AuraEngine:
    def __init__(self, target_dir: str):
        self.target_dir = Path(target_dir)

    def analyze_workspace(self):
        files_count = 0
        total_size = 0
        exts = {}
        for root, dirs, files in os.walk(self.target_dir):
            dirs[:] = [d for d in dirs if not d.startswith('.') and d not in ('venv', '__pycache__', 'node_modules')]
            for f in files:
                files_count += 1
                fp = Path(root) / f
                try:
                    total_size += fp.stat().st_size
                except:
                    pass
                ext = fp.suffix.lower()
                exts[ext] = exts.get(ext, 0) + 1
        return {
            "files_count": files_count,
            "total_size_kb": round(total_size / 1024, 2),
            "extensions": exts
        }
