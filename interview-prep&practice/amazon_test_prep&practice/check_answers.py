"""
Answer checker for the Amazon SQL practice exercises (ex01 ... ex07).

Each exercise file has three parts, marked by comment lines:
    -- ===== SETUP =====      creates the tables and sample data
    -- ===== SOLUTION =====   the model answer (one SELECT query)
    -- ===== EXPECTED =====   the rows the answer must return, one per line,
                              columns separated by "|" (NULL = empty)

How it works:
    1. Read the exercise file and split it into those three parts.
    2. Send SETUP + an answer query to PostgreSQL through the `psql` program.
    3. Compare the rows psql prints with the EXPECTED rows (order matters,
       just like HackerRank's hidden tests).

Usage (run from this folder):
    python check_answers.py                      # check every model solution
    python check_answers.py ex03                 # check one model solution
    python check_answers.py ex03 my_answer.sql   # check YOUR query for ex03

Connection: psql reads the usual PostgreSQL settings, for example
    PGDATABASE=postgres PGUSER=myname python check_answers.py
If psql is not on your PATH, point to it:  PSQL=/path/to/psql python check_answers.py

Only the Python standard library is used, so there is nothing to install.
"""

import glob
import os
import subprocess
import sys

# The comment lines that separate the three parts of an exercise file
SETUP_MARK = "-- ===== SETUP ====="
SOLUTION_MARK = "-- ===== SOLUTION ====="
EXPECTED_MARK = "-- ===== EXPECTED ====="

# Folder this script lives in, so it works from any current directory
HERE = os.path.dirname(os.path.abspath(__file__))


def read_exercise(path):
    """Split an exercise file into (setup_sql, solution_sql, expected_rows)."""
    with open(path, encoding="utf-8") as f:
        text = f.read()

    # Everything between the markers belongs to that part
    setup = text.split(SETUP_MARK)[1].split(SOLUTION_MARK)[0]
    solution = text.split(SOLUTION_MARK)[1].split(EXPECTED_MARK)[0]
    expected_block = text.split(EXPECTED_MARK)[1]

    # Expected rows are the "-- ..." lines right after the marker.
    # The first blank line ends the block (later comments are just notes).
    expected_rows = []
    for line in expected_block.strip().splitlines():
        if not line.startswith("--"):
            break
        expected_rows.append(normalise(line[2:]))
    return setup, solution, expected_rows


def normalise(row):
    """Remove spaces around each column, so '1 | Ben' and '1|Ben' are equal."""
    return "|".join(cell.strip() for cell in row.split("|"))


def run_sql(sql):
    """Run SQL with psql and return (ok, list_of_rows_or_error_text)."""
    psql = os.environ.get("PSQL", "psql")
    command = [
        psql,
        "-X",                        # ignore ~/.psqlrc so output is predictable
        "-q",                        # quiet: no "CREATE TABLE" / "INSERT" messages
        "-A",                        # unaligned output: columns joined by "|"
        "-t",                        # tuples only: no header, no "(3 rows)" footer
        "-v", "ON_ERROR_STOP=1",     # stop at the first SQL error
    ]
    try:
        result = subprocess.run(command, input=sql, capture_output=True, text=True)
    except FileNotFoundError:
        return False, f"Could not find '{psql}'. Add psql to your PATH or set PSQL=/path/to/psql."

    if result.returncode != 0:
        return False, result.stderr.strip()

    # Only the SELECT prints rows (setup is silent because of -q)
    rows = [normalise(line) for line in result.stdout.splitlines() if line != ""]
    return True, rows


def check(path, answer_sql=None):
    """Check one exercise. Uses the model solution unless answer_sql is given."""
    name = os.path.basename(path)
    setup, solution, expected = read_exercise(path)
    query = answer_sql if answer_sql is not None else solution

    # Hide PostgreSQL NOTICE messages (like "drop cascades to ...") so that
    # only real errors are shown
    quiet = "SET client_min_messages = warning;\n"
    ok, output = run_sql(quiet + setup + "\n" + query)

    if not ok:
        print(f"ERROR  {name}\n       {output}")
        return False
    if output == expected:
        print(f"PASS   {name}")
        return True

    # Show both results side by side so the difference is easy to spot
    print(f"FAIL   {name}")
    print("       expected:")
    for row in expected:
        print(f"         {row}")
    print("       got:")
    if not output:
        print("         (no rows)")
    for row in output:
        print(f"         {row}")
    return False


def find_exercise(prefix):
    """Turn 'ex03' (or 'ex03_group_by_having.sql') into the exercise's path."""
    matches = sorted(glob.glob(os.path.join(HERE, os.path.basename(prefix).split(".sql")[0] + "*.sql")))
    if not matches:
        sys.exit(f"No exercise file starts with '{prefix}'.")
    return matches[0]


def main(args):
    if len(args) == 0:
        # No arguments: check every model solution
        paths = sorted(glob.glob(os.path.join(HERE, "ex*.sql")))
        results = [check(p) for p in paths]
        print(f"\n{sum(results)} of {len(results)} exercises passed.")
        return all(results)

    path = find_exercise(args[0])
    if len(args) == 1:
        return check(path)

    # Two arguments: check the person's own query file against this exercise
    with open(args[1], encoding="utf-8") as f:
        return check(path, answer_sql=f.read())


if __name__ == "__main__":
    # Exit code 0 = everything passed, 1 = something failed (handy for scripts/CI)
    sys.exit(0 if main(sys.argv[1:]) else 1)
