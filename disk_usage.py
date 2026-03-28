#!/usr/bin/env python3
"""disk_usage - Directory size analyzer."""
import sys,os
def dir_size(path):
    total=0
    try:
        for entry in os.scandir(path):
            if entry.is_file(follow_symlinks=False):total+=entry.stat().st_size
            elif entry.is_dir(follow_symlinks=False):total+=dir_size(entry.path)
    except PermissionError:pass
    return total
def fmt_size(b):
    for u in["B","KB","MB","GB","TB"]:
        if b<1024:return f"{b:.1f}{u}"
        b/=1024
    return f"{b:.1f}PB"
def top_dirs(path,n=10,depth=1):
    items=[]
    try:
        for entry in os.scandir(path):
            if entry.is_dir(follow_symlinks=False):
                sz=dir_size(entry.path);items.append((sz,entry.name))
    except PermissionError:pass
    return sorted(items,reverse=True)[:n]
if __name__=="__main__":
    path=sys.argv[1] if len(sys.argv)>1 else "."
    n=int(sys.argv[2]) if len(sys.argv)>2 else 10
    total=dir_size(path);print(f"Total: {fmt_size(total)}\n")
    for sz,name in top_dirs(path,n):
        pct=sz/total*100 if total else 0;bar="█"*int(pct/2)
        print(f"{fmt_size(sz):>10} {pct:5.1f}% {bar} {name}")
