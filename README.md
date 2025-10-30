PES1UG23AM342_LAB5

---

## 🧾 Known Issues Table

| Issue Type               | Line(s)                  | Description                                      | Fix Approach |
|---------------------------|--------------------------|--------------------------------------------------|---------------|
| Mutable default argument  | 8                        | `logs=[]` shared across multiple calls           | Changed default to `None` and initialized inside the function |
| Missing docstrings        | 1, 8, 14, 22, 25, 31, 36, 41, 48 | Module and function docstrings missing | Added short, meaningful docstrings for each function |
| Naming convention         | 8, 14, 22, 25, 31, 36, 41 | Function names like `addItem`, `removeItem` not in snake_case | Renamed to `add_item`, `remove_item`, etc. |
| Insecure use of eval()    | 59                       | `eval()` used for parsing, unsafe for user input | Replaced with `ast.literal_eval()` |
| Bare except               | 19                       | Used `except:` without specifying type           | Replaced with `except Exception as e:` or specific error types |
| Global variable usage     | 27                       | `global` keyword used to access shared state     | Refactored to pass variables as function parameters |
| Unused import             | 2                        | `import logging` not used anywhere               | Removed unused import |
| String formatting         | 12                       | Used old `%` formatting                          | Converted to modern f-string syntax |
| File handling             | 26, 32                   | Used `open()` without `with` block or encoding   | Used `with open(..., encoding="utf-8") as f:` |
| Formatting / Blank lines  | Multiple                 | Missing blank lines before/after functions       | Added blank lines to comply with PEP8 |


1. Which issues were the easiest to fix, and which were the hardest? Why?

Easiest fixes:
The easiest were the style-related issues flagged by Flake8 — missing blank lines, long lines, and non-snake_case naming. They only required small edits.
Adding docstrings and removing unused imports were also straightforward and improved readability quickly.

Hardest fixes:
The security and structural fixes were trickier. Replacing eval() safely and removing the global variable meant adjusting how data flowed between functions.
These required testing to ensure the program still behaved correctly after changes.

2. Did the static analysis tools report any false positives? If so, describe one example.

Most warnings were accurate.
However, Pylint’s global variable warning (W0603) felt more like a stylistic note than a real bug in this small program.
The variable worked fine, but the tool still flagged it since globals are discouraged in larger systems.

3. How would you integrate static analysis tools into your actual software development workflow?

Set up Flake8, Pylint, and Bandit to run automatically using GitHub Actions or another CI pipeline.

Use pre-commit hooks so the checks run before every commit.

Add Black (for formatting) and isort (for import sorting) for consistent styling.

Make static analysis a regular part of code reviews and pull requests to maintain long-term code quality.

4. What tangible improvements did you observe in the code quality, readability, or potential robustness after applying the fixes?

Readability: Code now follows PEP8 standards and has clear naming and documentation.

Security: Removing eval() and using specific exceptions reduced vulnerabilities.

Maintainability: The code is cleaner, modular, and easier to extend.

Quality: My Pylint score improved from 4.8/10 → 10/10, reflecting a noticeable jump in structure, consistency, and robustness.