import unittest
import app


class Tests(unittest.TestCase):
    def setUp(self):
        import sqlite3
        self.db = sqlite3.connect(":memory:")
        self.addCleanup(self.db.close)
        self.db.execute("PRAGMA foreign_keys = ON")
        self.db.execute("BEGIN")
        app.migrate(self.db)

    def tearDown(self):
        self.assertEqual(self.db.execute("PRAGMA integrity_check").fetchone(), ("ok",))
        self.assertEqual(self.db.execute("PRAGMA foreign_key_check").fetchall(), [])
        self.db.rollback()
        self.assertEqual(self.db.execute("SELECT name FROM sqlite_master WHERE type='table'").fetchall(), [])

    def test_seed(self):
        for _ in range(2):
            app.seed(self.db,3,2)
        self.assertEqual(self.db.execute("SELECT team,count(*) FROM task GROUP BY team ORDER BY team").fetchall(),
                         [(1,2),(2,2),(3,2)])
        with self.assertRaises(ValueError):
            app.seed(self.db,-1,2)
