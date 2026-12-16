"""The generated SQL schema loads into SQLite (issue #163).

LinkML adds a parent-link column to each table held in a list, named after the parent class. On the
protein annotation tables its ``Protein_id`` clashed with our ``protein_id``, since SQLite ignores
case. ``scripts/rename_duplicate_sql_columns.py`` renames the added one.
"""

from __future__ import annotations

import importlib.util
import sqlite3
from pathlib import Path

import pytest

REPO = Path(__file__).resolve().parent.parent
SQL = REPO / "assets" / "sqlschema" / "lambda_ber_schema.sql"
SCRIPT = REPO / "scripts" / "rename_duplicate_sql_columns.py"

ANNOTATION_TABLES = ["FunctionalSite", "StructuralFeature", "ProteinProteinInteraction",
                     "MutationEffect", "PostTranslationalModification"]

spec = importlib.util.spec_from_file_location(SCRIPT.stem, SCRIPT)
script = importlib.util.module_from_spec(spec)
spec.loader.exec_module(script)

# What LinkML 1.9.4 writes for a Protein holding a list of Site, each with its own protein_id.
CLASH = """\
-- # Class: Protein
--     * Slot: id
-- # Class: Site
--     * Slot: protein_id
--     * Slot: Protein_id Description: Autocreated FK slot

CREATE TABLE "Protein" (
	id TEXT NOT NULL,
	PRIMARY KEY (id)
);CREATE INDEX "ix_Protein_id" ON "Protein" (id);
CREATE TABLE "Site" (
	id TEXT NOT NULL,
	protein_id TEXT NOT NULL,
	"Protein_id" TEXT,
	PRIMARY KEY (id),
	FOREIGN KEY("Protein_id") REFERENCES "Protein" (id)
);CREATE INDEX "ix_Site_id" ON "Site" (id);
"""


def load(ddl: str) -> sqlite3.Connection:
    connection = sqlite3.connect(":memory:")
    connection.executescript(ddl)
    return connection


def test_the_committed_schema_loads():
    load(SQL.read_text(encoding="utf-8"))


@pytest.mark.parametrize("table", ANNOTATION_TABLES)
def test_annotation_tables_keep_both_columns(table):
    """The accession the annotation states, and the link to the Protein row that holds it."""
    connection = load(SQL.read_text(encoding="utf-8"))
    columns = {row[1] for row in connection.execute(f'PRAGMA table_info("{table}")')}
    assert {"protein_id", "parent_protein_id"} <= columns
    links = {(row[3], row[2]) for row in connection.execute(f'PRAGMA foreign_key_list("{table}")')}
    assert ("parent_protein_id", "Protein") in links


def test_only_the_added_column_is_renamed():
    with pytest.raises(sqlite3.OperationalError, match="duplicate column name"):
        load(CLASH)
    fixed = script.rename_duplicate_columns(CLASH)
    load(fixed)
    assert "\tprotein_id TEXT NOT NULL,\n\tparent_protein_id TEXT,\n" in fixed
    assert "Slot: protein_id\n--     * Slot: parent_protein_id Description" in fixed
    assert 'INDEX "ix_Protein_id" ON "Protein" (id)' in fixed
    assert script.rename_duplicate_columns(fixed) == fixed


def test_a_table_with_no_clash_is_left_alone():
    ddl = CLASH.replace("\tprotein_id TEXT NOT NULL,\n", "")
    assert script.rename_duplicate_columns(ddl) == ddl


def test_our_own_reference_to_the_parent_is_not_taken_for_linkmls():
    """A Protein_ref slot of ours also points at Protein, but LinkML's column would be Protein_id."""
    ddl = CLASH.replace('"Protein_id" TEXT', '"Protein_ref" TEXT').replace(
        'KEY("Protein_id")', 'KEY("Protein_ref")').replace("\tprotein_id TEXT", "\tprotein_ref TEXT")
    with pytest.raises(ValueError, match="duplicate column"):
        script.rename_duplicate_columns(ddl)


def test_a_layout_the_script_does_not_know_stops_the_build(tmp_path):
    """Spaces for tabs: nothing is recognized, so the load check has to catch the clash."""
    ddl = CLASH.replace("\t", "    ")
    assert script.rename_duplicate_columns(ddl) == ddl
    path = tmp_path / "schema.sql"
    path.write_text(ddl, encoding="utf-8")
    with pytest.raises(sqlite3.OperationalError, match="duplicate column name"):
        script.main(path)
    assert path.read_text(encoding="utf-8") == ddl


def test_an_unrecognized_clash_stops_the_build():
    """Two of our own columns differing only in case are a schema mistake, not LinkML's doing."""
    ddl = CLASH.replace('\tFOREIGN KEY("Protein_id") REFERENCES "Protein" (id)\n', "").replace(
        "\tPRIMARY KEY (id),\n", "\tPRIMARY KEY (id)\n")
    with pytest.raises(ValueError, match="duplicate column"):
        script.rename_duplicate_columns(ddl)
