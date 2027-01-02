# Todo-List

A console to-do list written in pure Python.

## Features

- Add, edit, complete and remove tasks, and reopen a finished one
- Remove all finished tasks at once
- High, normal or low priority: important tasks come first, finished ones last
- Optional due dates, with a warning on late tasks
- Tasks are saved to `tasks.json`, so they are still there next time

## How to Run

You need Python 3. There is nothing to install.

```bash
python todo.py
```

```text
To-Do List:
1. [ ] Pay the bill (high) - due 2026-03-15
2. [ ] Buy milk (normal)
3. [x] Read a book (normal)
```

## Tests

```bash
python -m unittest
```

They also run on GitHub after every push.
