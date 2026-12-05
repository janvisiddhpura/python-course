### *Why file closing is required?*
- When the code has file open and write code but if forget to close it then the executed code will not written in that file because until closing the file the system will store it inside the memory buffer not in the actual file where it is needed to be written.

### *Context Manager:*
- It'll close the file automatically even when any error occurs in between that code.
- The code before the error e.g., file operations before an error will be executed because of the context manager.

### *example:*
```python
with open("test.txt", "w") as file:
    # other code
```

- Instead of vaiable assignment for the file, here contexual aliasing (as file) is used.

### *Database Connections:*
- Same as the file handling we need to handle states inside the database operations.

### *example:*
```python
titles = [
    (1, "ABC"),
    (2, "HIJ"),
    (3, "XYZ")
]
import sqlite3
with sqlite3.connect("books.db") as connection:
    cursor = connection.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS books(
            id INTEGER,
            title TEXT
        )
    """)   # run SQL command
    for id, title in titles:
        cursor.execute("INSERT INTO books VALUES (?, ?)", (id, title))
```

- The code using VS Code and SQLite Viewer extension enabled will provide visual view DB.