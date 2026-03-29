from disk_usage import scan, format_size, total_size, find_large
assert format_size(1024) == "1.0 KB"
assert format_size(1048576) == "1.0 MB"
results = scan(".", max_depth=1)
assert isinstance(results, list)
ts = total_size(".")
assert ts > 0
print("Disk usage tests passed")