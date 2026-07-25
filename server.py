from fastapi import FastAPI
from pydantic import BaseModel
# 1. Initialize your web server
app = FastAPI()

# 2. This is your server's memory (database)
# to uses this ofr simple database 
movies_db = [
    "Inception",
    "The Matrix",
    "Interstellar"
]

# 3. Define what data a user must send to add a movie
class NewMovie(BaseModel):
    title: str


# --- SERVER ROUTES ---

# Route 1: The Welcome Page (Home)
@app.get("/")
def home():
    return {"message": "Welcome to my very first web server!"}

# Route 2: Get the list of movies
@app.get("/movies")
def get_movies():
    return {"my_favorite_movies": movies_db}

# Route 3: Add a new movie to the list
@app.post("/movies")
def add_movie(movie: NewMovie):
    movies_db.append(movie.title)
    return {"message": f"Successfully added '{movie.title}'!", "current_list": movies_db}





# //////////prject 2//////////////
# from fastapi import FastAPI
# from pydantic import BaseModel

# app = FastAPI()

# # 1. This acts as our temporary database
# todo_db = {
#     1: {"task": "Buy groceries", "done": False},
#     2: {"task": "Learn FastAPI", "done": True}
# }

# # 2. This defines what data a user MUST send when creating a new task
# class TodoItem(BaseModel):
#     task: str
#     done: bool = False


# # --- THE API ENDPOINTS ---

# # READ ALL (GET): Fetch all tasks
# @app.get("/todos")
# def get_all_todos():
#     return todo_db

# # READ ONE (GET): Fetch a specific task using an ID in the URL
# @app.get("/todos/{todo_id}")
# def get_todo(todo_id: int):
#     return todo_db.get(todo_id, {"error": "Item not found"})

# # CREATE (POST): Add a new task using data sent in the request body
# @app.post("/todos")
# def create_todo(item: TodoItem):
#     # Find the next logical ID
#     new_id = max(todo_db.keys()) + 1
#     # Save it to our dictionary database
#     todo_db[new_id] = item.dict()
#     return {"message": "Success", "id": new_id, "data": todo_db[new_id]}

# # DELETE (DELETE): Remove a task
# @app.delete("/todos/{todo_id}")
# def delete_todo(todo_id: int):
#     if todo_id in todo_db:
#         del todo_db[todo_id]
#         return {"message": f"Deleted task {todo_id}"}
#     return {"error": "Item not found"}
