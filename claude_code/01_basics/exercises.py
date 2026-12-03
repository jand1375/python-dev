"""Lesson 1 exercises: variables and strings.

Replace each `TODO` line with your own code so the function returns the right
value. Check your work with:  pytest 01_basics

Each function has an example in its docstring showing input -> output.
"""


def greet(name):
    """Return a greeting for name.

    greet("John") -> "Hello, John!"
    """
    return "TODO"


def clean_hostname(raw):
    """Remove surrounding whitespace and make the hostname lowercase.

    clean_hostname("  Web-01 \\n") -> "web-01"
    """
    return "TODO"


def log_level(line):
    """Return the log level, which is the third word of the line.

    log_level("2026-12-02 19:45:01 ERROR disk full") -> "ERROR"
    """
    return "TODO"


def is_python_file(filename):
    """Return True if filename ends with .py, otherwise False.

    is_python_file("hello.py") -> True
    is_python_file("notes.txt") -> False
    """
    return "TODO"


def backup_name(name, date):
    """Build a backup file name from a name and a date.

    backup_name("photos", "2026-12-02") -> "photos_2026-12-02.tar.gz"
    """
    return "TODO"


def file_extension(filename):
    """Return the extension after the last dot, without the dot.

    file_extension("report.csv") -> "csv"
    file_extension("archive.tar.gz") -> "gz"
    Hint: look up str.rsplit, or split and take the last item with [-1].
    """
    return "TODO"
