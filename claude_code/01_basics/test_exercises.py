"""Checks for exercises.py. Run with:  pytest 01_basics"""

from exercises import (
    backup_name,
    clean_hostname,
    file_extension,
    greet,
    is_python_file,
    log_level,
)


def test_greet():
    assert greet("John") == "Hello, John!"
    assert greet("NixOS") == "Hello, NixOS!"


def test_clean_hostname():
    assert clean_hostname("  Web-01 \n") == "web-01"
    assert clean_hostname("DB-SERVER") == "db-server"


def test_log_level():
    assert log_level("2026-12-02 19:45:01 ERROR disk full") == "ERROR"
    assert log_level("2026-12-02 19:46:00 INFO backup done") == "INFO"


def test_is_python_file():
    assert is_python_file("hello.py") is True
    assert is_python_file("notes.txt") is False
    assert is_python_file("python_notes.md") is False


def test_backup_name():
    assert backup_name("photos", "2026-12-02") == "photos_2026-12-02.tar.gz"


def test_file_extension():
    assert file_extension("report.csv") == "csv"
    assert file_extension("archive.tar.gz") == "gz"
