import os

TEXT = "Fleetwood Mac Dreams for four hours straight on a freezing January night bus home because that exact drum hit at 1:42 felt like the only solid thing left after she left."

# Build content with single newline
content = ''.join([TEXT, chr(10)])

# Validate content per rules
if not (1 <= len(content) <= 200 and content.strip()):
    raise ValueError("Invalid content")

# Determine output directory
out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)

# Write to primary entry.txt
out_path = os.path.join(out_dir, "entry.txt")
with open(out_path, "w", encoding="utf-8") as f:
    f.write(content)

# Best-effort write to /output/entry.txt if out_dir is different
if out_dir != "/output":
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(content)
    except Exception:
        pass

# Print path and character count
print(f"{out_path} {len(content)}")
