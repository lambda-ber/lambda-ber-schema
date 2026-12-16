#!/usr/bin/env python3
"""
Rename the SQL columns that LinkML adds where they clash with a column of our own.

LinkML's SQL generator links a row back to its parent with a column named after the parent class:
"Protein_id" on FunctionalSite. FunctionalSite already has our protein_id, and SQLite ignores case in
column names, so the file would not load. This renames the added column to parent_protein_id, in the
tables where it clashes and nowhere else. `make gen-project` runs it on the file it has just written.

Remove this, its call in the Makefile and its test once linkml/linkml#4389 is fixed.
"""

from __future__ import annotations

import re
import sqlite3
import sys
from pathlib import Path

# These patterns follow the layout LinkML 1.9.4 writes: one
# column per line, after a tab, with its type in capitals. If a new version lays the file out
# differently, they match nothing and the file is left as it was. main() then fails to load it, so
# the build stops rather than writing a file with the clash in it.
TABLE = re.compile(r'^CREATE TABLE "?(?P<name>\w+)"? \(\n(?P<body>.*?)^\)', re.M | re.S)
COLUMN = re.compile(r'^\t"?(\w+)"? (?!KEY\b)[A-Z]', re.M)
FOREIGN_KEY = re.compile(r'FOREIGN KEY\("?(\w+)"?\) REFERENCES "?(\w+)"? \("?(\w+)"?\)')


def clashing_columns(body: str) -> list[str]:
    """The LinkML-added columns of one table that match another of its columns, ignoring case."""
    columns = COLUMN.findall(body)
    lowered = [column.lower() for column in columns]
    if len(set(lowered)) == len(lowered):
        return []
    # LinkML's name is exactly the parent class and its key: Protein_id, for Protein (id).
    added = {column for column, parent, key in FOREIGN_KEY.findall(body)
             if column == f"{parent}_{key}"}
    clashing = [c for c in columns if lowered.count(c.lower()) > 1 and c in added]
    remaining = [c.lower() for c in columns if c not in clashing]
    if len(set(remaining)) != len(remaining):
        raise ValueError(f"cannot tell which duplicate column LinkML added, among {columns}")
    return clashing


def rename_duplicate_columns(ddl: str) -> str:
    """The DDL with every clashing LinkML-added column renamed to parent_<name>, in lower case."""

    renamed = []

    def fix(table: re.Match[str]) -> str:
        text = table.group(0)
        for column in clashing_columns(table["body"]):
            text = text.replace(f'"{column}"', f"parent_{column.lower()}")
            renamed.append((table["name"], column))
        return text

    ddl = TABLE.sub(fix, ddl)
    # The comments at the top of the file list each class's columns; keep them in step. Nothing checks
    # this: if LinkML words them differently, they keep the old name and the SQL is still right.
    for table_name, column in renamed:
        ddl = re.sub(
            rf"(^-- # (?:Abstract )?Class: {table_name}\b(?:(?!^-- # ).)*?^-- +\* Slot: ){column}\b",
            rf"\g<1>parent_{column.lower()}", ddl, count=1, flags=re.M | re.S)
    return ddl


def main(path: Path) -> None:
    ddl = rename_duplicate_columns(path.read_text(encoding="utf-8"))
    # Stop the build here if the file still does not load, rather than leave it for a user to find.
    with sqlite3.connect(":memory:") as connection:
        connection.executescript(ddl)
    path.write_text(ddl, encoding="utf-8")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(f"usage: {sys.argv[0]} <file.sql>")
    main(Path(sys.argv[1]))
