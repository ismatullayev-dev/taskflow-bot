def reply(service,user,text):
    command,_,argument = text.strip().partition(" ")
    command = command.split("@",1)[0]
    try:
        if command == "/add":
            title,sep,due = argument.partition("|")
            return f"Task #{service.add(user,title,due.strip() if sep else None)} created"
        if command == "/done":
            task_id = int(argument)
            return "Completed" if service.done(user,task_id) else "Open task not found"
        if command == "/tasks":
            return "\n".join(f'{"✓" if t["done"] else "○"} #{t["id"]} {t["title"]} — {t["due"] or "no deadline"}' for t in service.list(user)) or "No tasks"
    except ValueError:
        return "Usage: /add Title | YYYY-MM-DD or /done ID"
    return "/add Title | YYYY-MM-DD\n/tasks\n/done ID"
