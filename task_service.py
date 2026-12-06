from task_models import validate_task

class Tasks:
    def __init__(self,store):
        self.store = store
    def add(self,user,title,due=None):
        title,due = validate_task(title,due)
        return self.store.add(user,title,due)
    def list(self,user):
        return self.store.list(user)
    def done(self,user,task):
        return self.store.done(user,task)
