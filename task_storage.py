import sqlite3
from contextlib import closing

class TaskStore:
    def __init__(self,path):
        self.path = path
        with closing(self.connect()) as db, db:
            db.execute("CREATE TABLE IF NOT EXISTS tasks(id INTEGER PRIMARY KEY,user_id INTEGER NOT NULL,title TEXT NOT NULL,due TEXT,done INTEGER DEFAULT 0)")
    def connect(self):
        db = sqlite3.connect(self.path)
        db.row_factory = sqlite3.Row
        return db
    def add(self,user,title,due):
        with closing(self.connect()) as db, db:
            return db.execute("INSERT INTO tasks(user_id,title,due) VALUES (?,?,?)",(user,title,due)).lastrowid
    def list(self,user):
        with closing(self.connect()) as db:
            return [dict(r) for r in db.execute("SELECT * FROM tasks WHERE user_id=? ORDER BY done,due IS NULL,due,id",(user,))]
    def done(self,user,task):
        with closing(self.connect()) as db, db:
            return bool(db.execute("UPDATE tasks SET done=1 WHERE user_id=? AND id=? AND done=0",(user,task)).rowcount)
