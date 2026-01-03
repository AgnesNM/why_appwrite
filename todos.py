from appwrite.query import Query

class TodoService:
    def __init__(self, tables_db, database, table):
        self.tables_db = tables_db
        self.database = database
        self.table = table
    
    def get_all(self):
        """Retrieve all todos (default limit is 25)."""
        todos = self.tables_db.list_rows(
            database_id=self.database['$id'],
            table_id=self.table['$id']
        )
        self._print_todos(todos['rows'], "Todos")
    
    def get_completed(self):
        """Retrieve completed todos, limited to 5, ordered by creation date."""
        todos = self.tables_db.list_rows(
            database_id=self.database['$id'],
            table_id=self.table['$id'],
            queries=[
                Query.equal("isComplete", True),
                Query.order_desc("$createdAt"),
                Query.limit(5)
            ]
        )
        self._print_todos(todos['rows'], "Completed todos (limited to 5)")
    
    def get_incomplete(self):
        """Retrieve incomplete todos, ordered by title."""
        todos = self.tables_db.list_rows(
            database_id=self.database['$id'],
            table_id=self.table['$id'],
            queries=[
                Query.equal("isComplete", False),
                Query.order_asc("title")
            ]
        )
        self._print_todos(todos['rows'], "Incomplete todos (ordered by title)")
    
    def _print_todos(self, todos, header):
        """Helper method to print todos in a consistent format."""
        print(f"{header}:")
        for todo in todos:
            print(f"Title: {todo['title']}\nDescription: {todo['description']}\nIs Todo Complete: {todo['isComplete']}\n")