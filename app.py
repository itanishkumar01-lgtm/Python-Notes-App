"""Simple notes taker: Python + SQLite."""
import sqlite3
from pathlib import Path

BASE = Path(__file__).parent
DB_FILE = BASE / "notes.db"


def connect():
    conn = sqlite3.connect(DB_FILE)
    conn.executescript((BASE / "schema.sql").read_text())
    return conn


def add_note(conn, title, content):
    with conn:
        conn.execute("INSERT INTO notes (title, content) VALUES (?, ?)", (title, content))


def list_notes(conn):
    return conn.execute("SELECT id, title, content, created_at FROM notes ORDER BY id").fetchall()


def search_notes(conn, word):
    pattern = f"%{word}%"
    return conn.execute(
        "SELECT id, title, content, created_at FROM notes "
        "WHERE title LIKE ? OR content LIKE ? ORDER BY id",
        (pattern, pattern),
    ).fetchall()


def delete_note(conn, note_id):
    with conn:
        return conn.execute("DELETE FROM notes WHERE id = ?", (note_id,)).rowcount > 0


def show(rows):
    if not rows:
        print("No notes found.")
    for note_id, title, content, created in rows:
        print(f"\n[{note_id}] {title}  ({created})\n    {content}")


def main():
    conn = connect()
    while True:
        print("\n1. Add  2. View all  3. Search  4. Delete  5. Exit")
        choice = input("Choose: ").strip()
        if choice == "1":
            title = input("Title: ").strip()
            content = input("Note: ").strip()
            if title and content:
                add_note(conn, title, content)
                print("Saved.")
            else:
                print("Title and note cannot be empty.")
        elif choice == "2":
            show(list_notes(conn))
        elif choice == "3":
            show(search_notes(conn, input("Search word: ").strip()))
        elif choice == "4":
            note_id = input("Note ID: ").strip()
            if note_id.isdecimal() and delete_note(conn, int(note_id)):
                print("Deleted.")
            else:
                print("No note with that ID.")
        elif choice == "5":
            break
        else:
            print("Invalid choice.")
    conn.close()


if __name__ == "__main__":
    main()
