import tempfile, os
from disk_usage import scan_dir, fmt_size
with tempfile.TemporaryDirectory() as td:
    with open(os.path.join(td, "a.txt"), "w") as f: f.write("hello")
    os.makedirs(os.path.join(td, "sub"))
    with open(os.path.join(td, "sub", "b.txt"), "w") as f: f.write("world!")
    r = scan_dir(td, 2)
    assert r["size"] == 11
    assert len(r["children"]) == 2
assert fmt_size(1024) == "1.0KB"
assert fmt_size(0) == "0.0B"
print("disk_usage tests passed")
