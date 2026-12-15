# Notes Taker (Python + SQL)

A small command-line app that demonstrates storing data with Python and SQLite.

## Features
Add, view, search and delete notes. Data stays saved after the program closes.

## Run
    python app.py

Needs Python 3 only (sqlite3 is built in). The database `notes.db` is created on first run.

## Files
- `app.py`: menu and database operations
- `schema.sql`: table definition

## SQL used
CREATE TABLE, INSERT, SELECT (with LIKE and ORDER BY), DELETE
