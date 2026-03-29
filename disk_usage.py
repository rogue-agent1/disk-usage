#!/usr/bin/env python3
"""Disk usage analyzer. Zero dependencies."""
import os, sys

def scan_dir(path, depth=1, _current=0):
    """Scan directory and return size info."""
    result = {"path": path, "size": 0, "children": []}
    try:
        entries = os.listdir(path)
    except PermissionError:
        return result
    for e in entries:
        fp = os.path.join(path, e)
        if os.path.isfile(fp):
            try:
                s = os.path.getsize(fp)
                result["size"] += s
                if _current < depth:
                    result["children"].append({"path": fp, "size": s, "children": []})
            except OSError:
                pass
        elif os.path.isdir(fp) and not os.path.islink(fp):
            child = scan_dir(fp, depth, _current + 1)
            result["size"] += child["size"]
            if _current < depth:
                result["children"].append(child)
    result["children"].sort(key=lambda x: x["size"], reverse=True)
    return result

def fmt_size(n):
    for u in ("B","KB","MB","GB","TB"):
        if n < 1024: return f"{n:.1f}{u}"
        n /= 1024
    return f"{n:.1f}PB"

def display(node, indent=0):
    lines = [f"{' '*indent}{fmt_size(node['size']):>10}  {node['path']}"]
    for c in node["children"][:10]:
        lines.extend(display(c, indent+2))
    return lines

if __name__ == "__main__":
    p = sys.argv[1] if len(sys.argv) > 1 else "."
    d = int(sys.argv[2]) if len(sys.argv) > 2 else 2
    for l in display(scan_dir(p, d)):
        print(l)
