import tempfile
import unittest
from pathlib import Path
from task_service import Tasks
from task_storage import TaskStore
from task_handlers import reply

class TaskTests(unittest.TestCase):
    def test_isolation(self):
        with tempfile.TemporaryDirectory() as tmp:
            s = Tasks(TaskStore(Path(tmp)/"tasks.db"))
            task = s.add(1,"Learn Python","2026-12-10")
            self.assertFalse(s.done(2,task))
            self.assertEqual(s.list(2),[])
            self.assertTrue(s.done(1,task))
            self.assertTrue(s.list(1)[0]["done"])
    def test_help(self):
        self.assertIn("Usage",reply(None,1,"/done invalid"))
