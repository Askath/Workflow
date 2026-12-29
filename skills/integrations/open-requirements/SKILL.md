---
name: open-requirements
description: Open the project's requirements.md in MarkText on macOS when the user asks to open requirements or the project spec.
---

# Open requirements

Use the file the user specifies, otherwise use requirements.md at the current Git repository root (or the working directory outside Git). If the file is missing, report the path checked without creating a file.

From the project root, run `open -a MarkText requirements.md`. For a specified file, pass its quoted absolute path instead. Report any launch error.
