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
    "X11",
    "Chrome",
    ".rustup",
    "PrivateFrameworks",
    "FlowDelegatePlugins",
    "iOSSupport",
    "group.net.whatsapp.WhatsApp.shared",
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
    "Code Cache",
    "usr"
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
def build_tree(file_list):
    tree = {}
    for path in file_list:
        parts = path.split(os.sep)
        node = tree
        for part in parts:
            node = node.setdefault(part, {})
    return tree

def build_tree_with_counts(file_list):
    tree = {}
    for path in file_list:
        parts = path.split(os.sep)
        node = tree
        for part in parts[:-1]:
            node = node.setdefault(part, {})
        # Mark leaf file
        node.setdefault(parts[-1], None)
    return tree

def count_files(tree):
    if tree is None:
        return 1
    return sum(count_files(subtree) for subtree in tree.values())

def tree_to_html(tree, indent=0):
    html = ""
    for name, subtree in sorted(tree.items()):
        if subtree:
            html += " " * indent + f"<li><strong>{name}/</strong>\n"
            html += " " * indent + "<ul>\n"
            html += tree_to_html(subtree, indent + 2)
            html += " " * indent + "</ul></li>\n"
        else:
            html += " " * indent + f"<li>{name}</li>\n"
    return html

def tree_to_text(tree, prefix=""):
    lines = []
    for name, subtree in sorted(tree.items()):
        if subtree:
            lines.append(f"{prefix}{name}/")
            lines.extend(tree_to_text(subtree, prefix + "  "))
        else:
            lines.append(f"{prefix}{name}")
    return lines

def tree_to_text_with_counts(tree, prefix=""):
    lines = []
    for name, subtree in sorted(tree.items()):
        if subtree is not None:
            count = count_files(subtree)
            lines.append(f"{prefix}{name}/ ({count})")
            lines.extend(tree_to_text_with_counts(subtree, prefix + "  "))
    return lines

def generate_html_report(file_list, output_file="report.html"):
    tree = build_tree(file_list)
    html = "<html><body><h1>File Tree Report</h1><ul>\n"
    html += tree_to_html(tree)
    html += "</ul></body></html>"
    with open(output_file, "w") as f:
        f.write(html)

def generate_text_report(file_list, output_file="report.txt"):
    tree = build_tree(file_list)
    lines = ["File Tree Report:"]
    lines.extend(tree_to_text(tree))
    with open(output_file, "w") as f:
        f.write("\n".join(lines))

def generate_text_report_with_counts(file_list, output_file="report.txt"):
    tree = build_tree_with_counts(file_list)
    lines = ["File Tree Report (directory counts):"]
    lines.extend(tree_to_text_with_counts(tree))
    with open(output_file, "w") as f:
        f.write("\n".join(lines))

if __name__ == "__main__":
    generate_file_list()
    with open("filelist.txt") as f:
        files = [line.strip() for line in f if line.strip()]
    generate_text_report_with_counts(files)