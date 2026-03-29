#!/usr/bin/env python3
"""Disk usage analyzer. Zero dependencies."""
import os, sys

def scan(path, max_depth=3, min_size=0):
    results = []
    try:
        total = 0
        for entry in os.scandir(path):
            try:
                if entry.is_file(follow_symlinks=False):
                    size = entry.stat(follow_symlinks=False).st_size
                    total += size
                    if size >= min_size:
                        results.append({"path": entry.path, "size": size, "type": "file"})
                elif entry.is_dir(follow_symlinks=False) and max_depth > 0:
                    sub = scan(entry.path, max_depth-1, min_size)
                    sub_size = sum(r["size"] for r in sub)
                    total += sub_size
                    results.append({"path": entry.path, "size": sub_size, "type": "dir", "children": sub})
            except (PermissionError, OSError): pass
        results.sort(key=lambda r: r["size"], reverse=True)
    except (PermissionError, OSError): pass
    return results

def format_size(size):
    for unit in ("B", "KB", "MB", "GB", "TB"):
        if size < 1024: return f"{size:.1f} {unit}"
        size /= 1024
    return f"{size:.1f} PB"

def report(results, prefix="", top=10):
    lines = []
    for r in results[:top]:
        icon = "📁" if r["type"] == "dir" else "📄"
        name = os.path.basename(r["path"])
        lines.append(f"{prefix}{icon} {format_size(r['size']):>10}  {name}")
    return "\n".join(lines)

def total_size(path):
    total = 0
    for root, dirs, files in os.walk(path):
        for f in files:
            try: total += os.path.getsize(os.path.join(root, f))
            except: pass
    return total

def find_large(path, min_size=1048576, max_results=20):
    results = []
    for root, dirs, files in os.walk(path):
        for f in files:
            fp = os.path.join(root, f)
            try:
                size = os.path.getsize(fp)
                if size >= min_size:
                    results.append({"path": fp, "size": size})
            except: pass
    results.sort(key=lambda r: r["size"], reverse=True)
    return results[:max_results]

if __name__ == "__main__":
    import argparse
    p = argparse.ArgumentParser(description="Disk usage")
    p.add_argument("path", nargs="?", default=".")
    p.add_argument("-d", "--depth", type=int, default=2)
    p.add_argument("-n", "--top", type=int, default=15)
    args = p.parse_args()
    results = scan(args.path, args.depth)
    print(report(results, top=args.top))
    print(f"\nTotal: {format_size(total_size(args.path))}")
