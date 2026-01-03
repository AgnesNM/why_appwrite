from dotenv import load_dotenv
import os

from appwrite.client import Client
from database import TodoDatabase
from seed import TodoSeed
from todos import TodoService

load_dotenv()

client = Client()
client.set_endpoint(os.getenv('APPWRITE_ENDPOINT'))
client.set_project(os.getenv('APPWRITE_PROJECT_ID'))
client.set_key(os.getenv('APPWRITE_API_KEY'))

# Initialize database
todo_db = TodoDatabase(client)
todo_db.prepare()

# Seed database
seeder = TodoSeed(todo_db.tables_db, todo_db.database, todo_db.table)
seeder.seed()

# Query todos
todo_service = TodoService(todo_db.tables_db, todo_db.database, todo_db.table)
todo_service.get_all()
todo_service.get_completed()
todo_service.get_incomplete()