from appwrite.services.tables_db import TablesDB
from appwrite.id import ID

class TodoDatabase:
    def __init__(self, client):
        self.tables_db = TablesDB(client)
        self.database = None
        self.table = None
    
    def prepare(self):
        """Initialize the database and table with required columns."""
        self._create_database()
        self._create_table()
        self._create_columns()
    
    def _create_database(self):
        self.database = self.tables_db.create(
            database_id=ID.unique(),
            name='TodosDB'
        )
    
    def _create_table(self):
        self.table = self.tables_db.create_table(
            database_id=self.database['$id'],
            table_id=ID.unique(),
            name='Todos'
        )
    
    def _create_columns(self):
        db_id = self.database['$id']
        table_id = self.table['$id']
        
        self.tables_db.create_string_column(
            database_id=db_id,
            table_id=table_id,
            key='title',
            size=255,
            required=True
        )
        self.tables_db.create_string_column(
            database_id=db_id,
            table_id=table_id,
            key='description',
            size=255,
            required=False,
            default='This is a test description.'
        )
        self.tables_db.create_boolean_column(
            database_id=db_id,
            table_id=table_id,
            key='isComplete',
            required=True
        )