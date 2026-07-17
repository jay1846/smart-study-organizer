# Learning Log

## 2026-07-16
- Used `pathlib.Path` instead of `os.path` — cleaner syntax for joining 
  paths and checking existence (`path.exists()`, `path.is_file()`).
- `shutil.move()` fails if the destination folder doesn't exist, so I 
  need `target_folder.mkdir(parents=True, exist_ok=True)` before moving.
- Classification is currently keyword-based (simple `in` check on 
  lowercased filename). This is fragile — works for demo files but 
  won't scale to messy real-world filenames. Might revisit with 
  regex or AI-based classification in a later phase.
- Tested safely using a `test_files/` folder instead of real Downloads 
  to avoid accidentally moving real files during development.
