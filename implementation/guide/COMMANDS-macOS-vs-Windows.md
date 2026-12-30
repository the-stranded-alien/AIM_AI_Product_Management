# Commands on macOS and Windows

The guides show `python` and forward slashes. PowerShell accepts forward slashes too.

| What | macOS (Terminal) | Windows (PowerShell) |
|---|---|---|
| Check Python | `python3 --version` | `python --version` |
| Make your folder | `mkdir -p implementation/learner-pack` | `mkdir implementation\learner-pack` |
| Prepare module 1 | `python3 build_stage.py 1 implementation/learner-pack` | `python build_stage.py 1 implementation\learner-pack` |
| Go into it | `cd implementation/learner-pack` | `cd implementation\learner-pack` |
| Prepare module 2 | `python3 ../../build_stage.py 2 .` | `python ..\..\build_stage.py 2 .` |
| Check module 2 | `python3 ../check.py 2` | `python ..\check.py 2` |
| Compare | `python3 ../compare.py` | `python ..\compare.py` |
| Run a part | `python3 -m launchpack.value` | `python -m launchpack.value` |
| See where you are | `pwd` | `pwd` |
| List files | `ls` | `dir` |
| Copy a folder | `cp -r project project-copy` | `Copy-Item project project-copy -Recurse` |
| Open a folder in the file manager | `open .` | `explorer .` |
| Save an output into a file | `python3 -m launchpack.report > report.txt` | `python -m launchpack.report > report.txt` |
| Stop a command | Ctrl+C | Ctrl+C |

**Quotes:** `--controls "prompt only"` needs the double quotes on both systems, because there is a space in it.

**Strange letters in PowerShell?** Type `[Console]::OutputEncoding = [Text.Encoding]::UTF8` once, then run the command again.
