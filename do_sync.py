import subprocess



import os
import time

FILELIST = "filelist.txt"
RSYNC_DEST = "root@home.dickonreed.com:/mnt/990pro/mac-bad"  # Change this to your backup destination

def read_filelist(filelist_path):
    with open(filelist_path, "r") as f:
        return [line.strip() for line in f if line.strip()]

def is_accessible(path):
    abs_path = os.path.join('/', path.lstrip('/'))
    try:
        if os.path.isdir(abs_path):
            os.listdir(abs_path)
        else:
            os.stat(abs_path)
        return True
    except PermissionError:
        print(f"Skipping protected: {abs_path}")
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
    while True:
        if run_rsync():
            print("rsync completed successfully.")
            break
        else:
            print("rsync failed. Retrying in 30 seconds...")
            time.sleep(30)

if __name__ == "__main__":
    main()