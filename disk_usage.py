#!/usr/bin/env python3
"""Disk usage analyzer — find largest directories and files."""
import sys, os
def dir_size(path):
    total = 0
    try:
        for entry in os.scandir(path):
            if entry.is_file(follow_symlinks=False): total += entry.stat().st_size
            elif entry.is_dir(follow_symlinks=False): total += dir_size(entry.path)
    except PermissionError: pass
    return total
def fmt_size(n):
    for u in ["B","KB","MB","GB","TB"]:
        if n < 1024: return f"{n:.1f}{u}"
        n /= 1024
def cli():
    path = sys.argv[1] if len(sys.argv) > 1 else "."
    depth = int(sys.argv[2]) if len(sys.argv) > 2 else 1
    items = []
    try:
        for entry in os.scandir(path):
            if entry.is_dir(follow_symlinks=False):
                items.append((dir_size(entry.path), entry.name + "/"))
            else:
                items.append((entry.stat().st_size, entry.name))
    except PermissionError: pass
    items.sort(reverse=True)
    total = sum(s for s, _ in items)
    for size, name in items[:20]:
        bar = "█" * int(size / max(1, total) * 30)
        print(f"  {fmt_size(size):>10}  {bar:<30}  {name}")
    print(f"  {'─'*10}"); print(f"  {fmt_size(total):>10}  TOTAL")
if __name__ == "__main__": cli()
