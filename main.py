from pydantic import BaseModel
from pathlib import Path
import json
from fastapi import FastAPI
app = FastAPI()
DATA_FILE = Path(__file__).parent/"data.json"


#functioning
class TodoCreate(BaseModel):
  title : str
 
def todolist(todo):
  sid = largest_id()+1
  data = load_data()
  todo["id"] = sid
  todo["completed"] = False
  data.append(todo)
  save_data(data)
  
def largest_id():
  data = load_data()
  return max(todo["id"] for todo in data)
  
#Storage
def load_data():
  with open(DATA_FILE, "r") as file:
    return json.load(file)

def save_data(data):
  with open(DATA_FILE, "w") as file:
    json.dump(data, file, indent=4)
    
#API
@app.get("/todos")
def get_todos():
  return load_data()

@app.get("/todos/{todo_id}")
def get_todo(todo_id:int):
  data = load_data()
  for todo in data:
    if todo["id"] == todo_id:
      return todo

@app.post("/todos")
def create_todos(todo: TodoCreate):
  todolist(todo.model_dump())
  
@app.patch("/todos/{todo_id}")
def task_completed(todo_id: int):
  data = load_data()
  for todo in data:
    if  todo["id"] == todo_id:
      todo["completed"] = True
      save_data(data)
      return todo
    
@app.delete("/todos/{todo_id}")
def delete_task(todo_id: int):
  data = load_data()
  for todo in data:
    if todo["id"] == todo_id:
      data.remove(todo)
      save_data(data)
      return "Successfully removed"
print(largest_id())