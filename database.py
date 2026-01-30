import sqlite3

class Database:
    def __init__(self, db_file):
        self.conn = sqlite3.connect(db_file)
        self.cur = self.conn.cursor()
        self.cur.execute(
            "CREATE TABLE IF NOT EXISTS text_records (id INTEGER PRIMARY KEY, title TEXT, content TEXT)"
        )
        self.conn.commit()

    def fetch_all(self):
        self.cur.execute("SELECT * FROM text_records")
        rows = self.cur.fetchall()
        return rows

    def insert(self, title, content):
        self.cur.execute("INSERT INTO text_records VALUES (NULL, ?, ?)", (title, content))
        self.conn.commit()

    def remove(self, id):
        self.cur.execute("DELETE FROM text_records WHERE id=?", (id,))
        self.conn.commit()

    def update(self, id, title, content):
        self.cur.execute(
            "UPDATE text_records SET title=?, content=? WHERE id=?", (title, content, id)
        )
        self.conn.commit()

    def __del__(self):
        self.conn.close()
