"""
Smart Study Organizer - Phase 1
Automatically classifies files by type/keyword into study category folders.
"""

from pathlib import Path
import shutil

# Where files come from
SOURCE_DIR = Path.home() / "Downloads"

# Where organized files go
DEST_DIR = Path.cwd() / "Study"

# Rules: category -> keywords or extensions to match
CATEGORY_RULES = {
    "Computer_Science": ["os", "operating_system", "algorithm", "database"],
    "AI": ["transformer", "neural", "machine_learning", "deep_learning"],
    "Programming": [".zip", ".py", "assignment"],
}


def classify_file(filename: str) -> str:
    """Return the category name a file belongs to, based on its filename."""
    name_lower = filename.lower()
    for category, keywords in CATEGORY_RULES.items():
        for keyword in keywords:
            if keyword in name_lower:
                return category
    return "Uncategorized"


def organize_files(source: Path, destination: Path):
    """Scan source folder and move files into category subfolders under destination."""
    if not source.exists():
        print(f"Source folder not found: {source}")
        return

    for file in source.iterdir():
        if file.is_file():
            category = classify_file(file.name)
            target_folder = destination / category
            target_folder.mkdir(parents=True, exist_ok=True)

            target_path = target_folder / file.name
            shutil.move(str(file), str(target_path))
            print(f"Moved: {file.name} -> {category}/")


if __name__ == "__main__":
    organize_files(SOURCE_DIR, DEST_DIR)
