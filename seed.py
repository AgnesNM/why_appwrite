from appwrite.id import ID

class TodoSeed:
    def __init__(self, tables_db, database, table):
        self.tables_db = tables_db
        self.database = database
        self.table = table
    
    def seed(self):
        """Populate the database with sample todo data."""
        test_todos = [
            {
                'title': "Buy apples",
                'description': "At least 2KGs",
                'isComplete': True
            },
            {
                'title': "Wash the apples",
                'isComplete': True
            },
            {
                'title': "Cut the apples",
                'description': "Don't forget to pack them in a box",
                'isComplete': False
            }
        ]
        
        for todo in test_todos:
            self.tables_db.create_row(
                database_id=self.database['$id'],
                table_id=self.table['$id'],
                row_id=ID.unique(),
                data=todo
            )