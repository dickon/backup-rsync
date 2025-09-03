import os
import fnmatch
import time

# Base directory to scan
BASE_DIR = "/"

# Glob-style file patterns to exclude
EXCLUDE_PATTERNS = [
    "*.sps", "*.db", "*.pptx", "*.dll", "*.exe", "*.vhdx", "*.raw", "*.wav"
]

# Directory names or partial paths to exclude
EXCLUDE_DIRS = [
    "Logs",
    ".rustup",
    "Applications",
    "CommandLineTools",
    "com.apple.coresymbolicationd",
    "Caches",
    "OneDrive.noindex",
    "OneDrive-Personal",
    "System/Volumes/Data/Users/dickon/Library/CloudStorage/OneDrive-Personal/Bun and Bee Fac",
    "User Data",
    "NVIDIA",
    "Connor and Christina All",
    "Code Cache"
]

def should_exclude(path):
    rel_path = os.path.relpath(path, BASE_DIR)
    # Match file patterns
    for pattern in EXCLUDE_PATTERNS:
        if fnmatch.fnmatch(os.path.basename(path), pattern):
            return True
    # Match directory exclusions
    for excl in EXCLUDE_DIRS:
        if rel_path.startswith(excl) or f"/{excl}/" in rel_path:
            return True
    return False

def generate_file_list(output_file="filelist.txt"):
    count =0
    t0 = time.time()
    with open(output_file, "w") as f:
        for root, dirs, files in os.walk(BASE_DIR):
            # Prune excluded directories
            dirs[:] = [d for d in dirs if not should_exclude(os.path.join(root, d))]
            for file in files:
                full_path = os.path.join(root, file)
                if not should_exclude(full_path):
                    rel_path = os.path.relpath(full_path, BASE_DIR)
                    f.write(rel_path + "\n")
                    count = count + 1
                    if count %1000 == 0:
                        print(f"{time.time() - t0:.1f}s processed {count} files at {count/(time.time()-t0):.0f}fps, at {full_path} after ")
                        
if __name__ == "__main__":
    generate_file_list()