import unittest
from main import Tasks
class Test(unittest.TestCase):
 def test_isolation(self):
  t=Tasks(":memory:"); t.handle(1,"/add Learn Python"); self.assertIn("Learn Python",t.handle(1,"/list")); self.assertEqual(t.handle(2,"/list"),"No tasks.")
