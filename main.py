import os, sqlite3, json, urllib.request, time
class Tasks:
    def __init__(self,path="tasks.sqlite"):
        self.db=sqlite3.connect(path)
        self.db.execute("CREATE TABLE IF NOT EXISTS tasks(id INTEGER PRIMARY KEY, owner INTEGER, title TEXT, done INTEGER DEFAULT 0)")
    def handle(self,owner,text):
        cmd,_,arg=text.strip().partition(" ")
        if cmd=="/add" and arg and len(arg)<=200:
            with self.db:
                n=self.db.execute("INSERT INTO tasks(owner,title) VALUES(?,?)",(owner,arg)).lastrowid
            return f"Task #{n} added."
        if cmd=="/done" and arg.isdecimal() and len(arg)<18:
            with self.db:
                n=self.db.execute("UPDATE tasks SET done=1 WHERE owner=? AND id=?",(owner,int(arg))).rowcount
            return "Done!" if n else "Task not found."
        if cmd=="/list":
            rows=self.db.execute("SELECT id,title,done FROM tasks WHERE owner=? ORDER BY id DESC LIMIT 20",(owner,))
            return "\n".join(f"{i} {'✓' if d else '○'} {t}" for i,t,d in rows) or "No tasks."
        return "/add title | /list | /done id"
def api(method,**data):
    url=f"https://api.telegram.org/bot{os.environ['BOT_TOKEN']}/{method}"
    req=urllib.request.Request(url,json.dumps(data).encode(),{"Content-Type":"application/json"})
    with urllib.request.urlopen(req,timeout=40) as r:
        return json.load(r)["result"]
def main():
    tasks=Tasks(); offset=0
    while True:
        try:
            for update in api("getUpdates",offset=offset,timeout=25):
                offset=update["update_id"]+1
                m=update.get("message",{})
                if m.get("chat",{}).get("type")=="private":
                    chat=m["chat"]["id"]
                    api("sendMessage",chat_id=chat,text=tasks.handle(chat,m.get("text",""))[:4000])
        except (OSError,ValueError,KeyError):
            time.sleep(3)
if __name__=="__main__": main()
