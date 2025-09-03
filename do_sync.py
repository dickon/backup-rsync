import subprocess



import os
import time

FILELIST = "filelist.txt"
RSYNC_DEST = "/path/to/backup"  # Change this to your backup destination

def read_filelist(filelist_path):
    with open(filelist_path, "r") as f:
        return [line.strip() for line in f if line.strip()]

def is_accessible(path):
    try:
        if os.path.isdir(path):
            os.listdir(path)
        else:
            os.stat(path)
        return True
    except PermissionError:
        print(f"Skipping protected: {path}")
        return False

def run_rsync():
    rsync_cmd = [
        "rsync",
        "-avh",
        "--progress",
        "--files-from=" + FILELIST,
        "/",
        RSYNC_DEST
    ]
    print("Running:", " ".join(rsync_cmd))
    result = subprocess.run(rsync_cmd)
    return result.returncode == 0

def main():
    files = read_filelist(FILELIST)
    accessible_files = [f for f in files if is_accessible(f)]
    if not accessible_files:
        print("No accessible files to sync.")
        return
    while True:
        if run_rsync():
            print("rsync completed successfully.")
            break
        else:
            print("rsync failed. Retrying in 30 seconds...")
            time.sleep(30)

if __name__ == "__main__":
    main()