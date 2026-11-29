import os
import shutil

CATEGORIES = {
    "Documents": [".pdf", ".doc", ".docx", ".txt", ".xlsx", ".pptx", ".csv"],
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".bmp"],
    "Videos": [".mp4", ".mkv", ".avi", ".mov"],
    "Archives": [".zip", ".rar", ".7z", ".tar", ".gz"],
    "Code": [".py", ".js", ".html", ".css", ".java", ".c", ".cpp"],
}

EXTENSION_MAP = {ext: category
                 for category, extensions in CATEGORIES.items()
                 for ext in extensions}


def get_category(filename):
    """Return the category folder name for a file."""
    ext = os.path.splitext(filename)[1].lower()
    return EXTENSION_MAP.get(ext, "Others")


def unique_path(directory, filename):
    """Return a path that does not clash with an existing file."""
    path = os.path.join(directory, filename)
    if not os.path.exists(path):
        return path
    name, ext = os.path.splitext(filename)
    counter = 1
    while True:
        path = os.path.join(directory, f"{name}_{counter}{ext}")
        if not os.path.exists(path):
            return path
        counter += 1


def create_demo_files(folder):
    """Create sample files, including one that causes a naming collision."""
    os.makedirs(folder, exist_ok=True)
    names = ["photo1.jpg", "photo2.png", "notes.txt", "report.pdf",
             "movie.mp4", "backup.zip", "script.py", "data.xyz"]
    for name in names:
        with open(os.path.join(folder, name), "w") as f:
            f.write("demo")
    docs = os.path.join(folder, "Documents")
    os.makedirs(docs, exist_ok=True)
    with open(os.path.join(docs, "report.pdf"), "w") as f:
        f.write("existing file")
    print(f"Created demo files in '{folder}'")


def organize(folder):
    """Move files into category folders. Return (summary, error_count)."""
    summary = {}
    errors = 0
    with os.scandir(folder) as entries:
        files = [e for e in entries if e.is_file()]

    for entry in files:
        category = get_category(entry.name)
        target_dir = os.path.join(folder, category)
        try:
            os.makedirs(target_dir, exist_ok=True)
            destination = unique_path(target_dir, entry.name)
            shutil.move(entry.path, destination)
            summary[category] = summary.get(category, 0) + 1
            print(f"Moved {entry.name} -> "
                  f"{category}/{os.path.basename(destination)}")
        except PermissionError:
            print(f"Permission denied: {entry.name}")
            errors += 1
        except (FileExistsError, OSError) as e:
            print(f"Could not move {entry.name}: {e}")
            errors += 1
    return summary, errors


def print_summary(summary, errors):
    """Print a formatted execution summary."""
    total = sum(summary.values())
    print("\n===== EXECUTION SUMMARY =====")
    for category, count in sorted(summary.items()):
        print(f"{category:<12}: {count} file(s)")
    print("-----------------------------")
    print(f"Total files relocated: {total}")
    print(f"Errors: {errors}")
    print("=============================")


def main():
    print("--- Desktop File Organizer ---")
    print("1. Try with demo files")
    print("2. Organize my own folder")
    choice = input("Choose 1 or 2: ").strip()

    if choice == "1":
        folder = "demo_downloads"
        create_demo_files(folder)
    elif choice == "2":
        folder = input("Enter folder path: ").strip()
        if not os.path.isdir(folder):
            print("Folder not found.")
            return
    else:
        print("Invalid choice.")
        return

    summary, errors = organize(folder)
    print_summary(summary, errors)


if __name__ == "__main__":
    main()
