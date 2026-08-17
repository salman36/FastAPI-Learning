# from fastapi import FastAPI
# from pydantic import BaseModel

# app = FastAPI()
# Basic FastAPI application with multiple endpoints demonstrating path parameters, query parameters, and request body handling.

# @app.get("/")

# def home():
#     return {"message": "Hello, World! Welcome to FastAPI."}

# @app.get("/about")

# def about():
#     return {"message": "This is the about page."}

# @app.get("/contact/{name}")
# def contact(name: str):
#     return {"message": f"Hello, {name}! This is the contact page."}

# # path parameter example
# @app.get("/items/{item_id}")
# def get_product(item_id: int):
#     return {"product_id": item_id}


# # optional query parameter example
# @app.get("/search/")
# def get_search_results(name: str = None):
#     return {"message": f"Search results for query: {name}"}
    

# # default value for query parameter example
# @app.get("/greet/")
# def greet(name: str = "Guest"):
#     return {"message": f"Hello, {name}!"}


# #multiple query parameters example
# @app.get("/filter/")
# def filter_items(category: str = None, price: float = None):
#     filters = []
#     if category:
#         filters.append(f"Category: {category}")
#     if price:
#         filters.append(f"Price: {price}")
#     if filters:
#         return {"message": "Filters applied: " + ", ".join(filters)}
#     else:
#         return {"message": "No filters applied."}
    
# @app.post("/create-user/")
# def create_user(name: str, email: str):
#     return {"message": f"User '{name}' with email {email} created successfully."}

# @app.post("/user-submit/")
# def submit_form(user: dict):
#     return {
#         "message": "Form submitted successfully.",
#         "data" : user
#     }

# class User(BaseModel):
#     name: str
#     age: int
#     email: str
# @app.post("/create-user1/")
# def create_user1(user: User):
#     return {"message": f"User '{user.name}' with email {user.email} and age {user.age} created successfully."}

#understanding of pydantic models and how to use them in FastAPI for request body validation and data handling.


# class User(BaseModel):
#     name: str
#     age: int
#     email: str

# @app.post("/create-user1/")
# def create_user1(user: User):
#     return {"message": f"User '{user.name}' with email {user.email} and age {user.age} created successfully."}



# using multiple pydantic models to represent nested data structures in FastAPI, allowing for more complex request bodies and better data validation.
# class Address(BaseModel):
#     street: str
#     city: str
#     state: str
#     zip_code: str
# class User(BaseModel):
#     name: str
#     age: int
#     email: str
#     address: Address

# @app.post("/create-user2/")
# def create_user2(user: User):
#     return {
#         "message": f"User '{user.name}' with email {user.email} and age {user.age} created successfully.",
#         "address": f"{user.address.street}, {user.address.city}, {user.address.state} {user.address.zip_code}"
#     }


# crud operations Todo app example using FastAPI, demonstrating how to create, read, update, and delete items in an in-memory data store.
# class TodoItem(BaseModel):
#     id: int
#     title: str
#     description: str = None
#     completed: bool = False
# todos = []
# # create a new todo item
# @app.post("/todos/")
# def create_todo(todo: TodoItem):
#     todos.append(todo)
#     return {"message": "Todo created successfully.", "todo": todo}
# # get all todos
# @app.get("/todos/")
# def get_todos():
#     return {"todos": todos}

# # get a specific todo by id
# @app.get("/todos/{todo_id}")
# def get_todo(todo_id: int):
#     for todo in todos:
#         if todo.id == todo_id:
#             return {"todo": todo}
#     return {"message": "Todo not found"}
# # update a todo item
# @app.put("/todos/{todo_id}")
# def update_todo(todo_id: int, updated_todo: TodoItem):
#     for i, todo in enumerate(todos):
#         if todo.id == todo_id:
#             todos[i] = updated_todo
#             return {"message": "Todo updated successfully.", "todo": updated_todo}
#     return {"message": "Todo not found"}
# # delete a todo item
# @app.delete("/todos/{todo_id}") 
# def delete_todo(todo_id: int):
#     for i, todo in enumerate(todos):
#         if todo.id == todo_id:
#             del todos[i]
#             return {"message": "Todo deleted successfully."}
#     return {"message": "Todo not found"}



# path query and body parameters example with FastAPI, demonstrating how to handle different types of parameters in a single endpoint for more complex request handling.
# class User(BaseModel):
#     name: str
#     age: int
#     email: str
# users = []
# @app.post("/create-user/")
# def create_user(user: User):
#     users.append(user)
#     return {"message": f"User '{user.name}' with email {user.email} created successfully.", "user": user}

# @app.put("/update-user/{user_id}")
# def update_user(user_id: int, updated_user: User, notify: bool = False):
#     if user_id < len(users):
#         users[user_id] = updated_user
#         return {"message": f"User with ID {user_id} updated successfully.", "user": updated_user}
#     else:
#         return {"message": "User not found"}



# Response validation hide sensitive information and output formatting example with FastAPI, demonstrating how to use Pydantic models to control the structure of the response and exclude sensitive data.
# class User(BaseModel):
#     name: str
#     age: int
#     email: str
#     password: str
# class UserResponse(BaseModel):
#     name: str
#     age: int
#     email: str
# users = []
# @app.post("/create-user/")  
# def create_user(user: User):
#     users.append(user)
#     user_response = UserResponse(name=user.name, age=user.age, email=user.email)
#     return {"message": f"User '{user.name}' created successfully.", "user": user_response}


# class User(BaseModel):
#     name: str
#     age: int
#     email: str
#     password: str
# class UserResponse(BaseModel):
#     name: str
#     age: int
#     email: str
# @app.get("/users/", response_model=UserResponse)
# def get_users():
#     return {
#         "name" : "John Doe",
#         "age" : 30,
#         "email" : "john.doe@example.com",
#         "password" : "123456"

#     }



# HTTP Excetion handling Custom Exception handling Global error handling example with FastAPI, demonstrating how to create custom exceptions and handle them globally to provide consistent error responses across the application.
# from fastapi import HTTPException, Request
# from fastapi.responses import JSONResponse

# class ItemNotFoundException(HTTPException):
#     def __init__(self, item_id: int):
#         super().__init__(status_code=404, detail=f"Item with ID {item_id} not found.")

# global error handling example
# @app.exception_handler(ItemNotFoundException)
# def item_not_found_exception_handler(request: Request, exc: ItemNotFoundException):
#     return JSONResponse(
#         status_code=exc.status_code,
#         content={"message": exc.detail}
#     )



# items = {1: "Item 1", 2: "Item 2", 3: "Item 3"}
# @app.get("/items/{item_id}")
# def get_item(item_id: int):
#     if item_id in items:
#         return {"item_id": item_id, "name": items[item_id]}
#     else:
        # http exception handling example
        # raise HTTPException(status_code=404, detail="item not found")
        # custom exception handling example
        #raise ItemNotFoundException(item_id)
        # global error handling example
        # raise ItemNotFoundException(item_id)


# Dependency injection resueable logic using dependency injection example with FastAPI, demonstrating how to create reusable dependencies for common logic such as authentication, database connections, or other shared functionality across multiple endpoints.
# from fastapi import Depends,Header,HTTPException
# def common_logic():
#     return "This is common logic that can be reused across endpoints."
# @app.get("/endpoint1/")
# def endpoint1(data = Depends(common_logic)):
#     return data

# def current_user():
#     return {"username": "john_doe", "email": "john.doe@example.com"}
# @app.get("/user-profile/")
# def user_profile(user: dict = Depends(current_user)):
#     return {"message": "User profile retrieved successfully.", "user": user}

# def verify_token(x_token: str = Header(None)):
#     if x_token != "my-secret-token":
#         raise HTTPException(status_code=400, detail="Invalid X-Token header")
#     return {
#         "message": "Token is valid."
#     }

# @app.get("/secure-endpoint/")
# def secure_endpoint(data: dict = Depends(verify_token)):
#     return data


# Middleware example with FastAPI, demonstrating how to create custom middleware to process requests and responses, allowing for tasks such as logging, authentication, or modifying request/response data globally across the application.
# from fastapi import Request
# @app.middleware("http")
# async def log_requests(request: Request, call_next):
#     print(f"Incoming request: {request.method} {request.url}")
#     response = await call_next(request)
#     print(f"Outgoing response: {response.status_code}")
#     return response

# database integration  setup using sqlite
# import sqlite3
# def get_db_connection():
#     conn = sqlite3.connect('database.db',check_same_thread=False)
#     cursor = conn.cursor()
#     cursor.execute('''CREATE TABLE IF NOT EXISTS users (id INTEGER PRIMARY KEY, name TEXT, email TEXT)''')
#     conn.commit()
#     return conn
# get_db_connection()
#       

# @app.post("/")
# def create_user():
#     return {"message": "User created successfully."}
        # OR
        # conn = get_db_connection()
        # cursor = conn.cursor()
        # cursor.execute("INSERT INTO users (name, email) VALUES (?, ?)", ("John Doe", "john.doe@example.com"))
        # conn.commit()
        # user_id = cursor.lastrowid
        # conn.close()
        # return {"message": f"User 'John Doe' created successfully with ID {user_id}."} 


# database integration with SQLAlchemy example with FastAPI, demonstrating how to set up a database connection, define models, and perform CRUD operations using SQLAlchemy ORM within FastAPI endpoints.
# from sqlalchemy import create_engine,Column, Integer, String
# from sqlalchemy.orm import sessionmaker, declarative_base, Session
# from fastapi import FastAPI,Depends,HTTPException

# app = FastAPI()

# DATABASE_URL = "sqlite:///./test.db"
# engine = create_engine(DATABASE_URL,connect_args={"check_same_thread": False})
# SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
# Base = declarative_base()

# class Todo(Base):
#     __tablename__ = "todos"
#     id = Column(Integer, primary_key=True, index=True)
#     title = Column(String, index=True)
#     description = Column(String, index=True)

# Base.metadata.create_all(bind=engine)

# def get_db():
#     db = SessionLocal()
#     try:
#         yield db
#     finally:
#         db.close()

# @app.get("/")
# def home(db: Session = Depends(get_db)):
#     return {"message": "Hello, World! Welcome to FastAPI."}


# ===========CRUD operations using SQLAlchemy=============
# from sqlalchemy import create_engine,Column, Integer, String
# from sqlalchemy.orm import sessionmaker, declarative_base, Session
# from fastapi import FastAPI,Depends,HTTPException

# app = FastAPI()
#         # DATABASE_URL
# DATABASE_URL = "sqlite:///./test.db"
#         #Engine creation (DB connection)
# engine = create_engine(DATABASE_URL,connect_args={"check_same_thread": False})
#         # Session (DB operations key ley)
# SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
#                 # Base class for models
# Base = declarative_base()
#         # Table definition using SQLAlchemy ORM
# class Todo(Base):
#     __tablename__ = "todos"
#     id = Column(Integer, primary_key=True, index=True)
#     title = Column(String, index=True)
#     description = Column(String, index=True)
#         # Table creation in the database
# Base.metadata.create_all(bind=engine)
#         # Dependency to get DB session
# def get_db():
#     db = SessionLocal()
#     try:
#         yield db
#     finally:
#         db.close()

#         # Create a new todo item
# @app.post("/todos/")
# def create_todo(title: str, description: str, db: Session = Depends(get_db)):
#     new_todo = Todo(title=title, description=description)
#     db.add(new_todo)
#     db.commit()
#     db.refresh(new_todo)
#     return {"message": "Todo created successfully.", "todo": new_todo}

#         # Get all todo items
# @app.get("/todos/")
# def get_todos(db: Session = Depends(get_db)):
#     todos = db.query(Todo).all()
#     return {"todos": todos}


#         # Get a specific todo item by ID
# @app.get("/todos/{todo_id}")
# def get_todo(todo_id: int, db: Session = Depends(get_db)):
#     todo = db.query(Todo).filter(Todo.id == todo_id).first()
#     if not todo:
#         raise HTTPException(status_code=404, detail="Todo not found")
#     return {"todo": todo}


#         # Update a specific todo item by ID
# @app.put("/todos/{todo_id}")
# def update_todo(todo_id: int, title: str, description: str, db: Session = Depends(get_db)):
#     todo = db.query(Todo).filter(Todo.id == todo_id).first()
#     if not todo:
#         raise HTTPException(status_code=404, detail="Todo not found")
#     todo.title = title
#     todo.description = description
#     db.commit()
#     db.refresh(todo)
#     return {"message": "Todo updated successfully.", "todo": todo}

#         # Delete a specific todo item by ID
# @app.delete("/todos/{todo_id}")
# def delete_todo(todo_id: int, db: Session = Depends(get_db)):
#     todo = db.query(Todo).filter(Todo.id == todo_id).first()
#     if not todo:
#         raise HTTPException(status_code=404, detail="Todo not found")
#     db.delete(todo)
#     db.commit()
#     return {"message": "Todo deleted successfully."}

# =================async await ======================
# import asyncio
# import time
# import asyncio
# from fastapi import FastAPI

# app = FastAPI()

# # Processing function
# async def processing():
#     print("Loading...")
#     await asyncio.sleep(5)

#     print("Still processing...")
#     await asyncio.sleep(5)

#     print("Processing completed!")
#     return "Task Done"

# @app.get("/")
# async def home():
#     result = await processing()
#     return {
#         "message": "Hello, World! Welcome to FastAPI.",
#         "result": result
#         }

# ================= Authentication ====================== #
 # Create token
# from fastapi import FastAPI, Depends, HTTPException, status, Header
# from jose import JWTError, jwt
# from datetime import datetime, timedelta, timezone
# app = FastAPI()

# SECRET_KEY = "jsdhfsdkjf@#$#$%&*()_+"
# ALGORITHM = "HS256"
# ACCESS_TOKEN_EXPIRE_MINUTES = 30

# def create_access_token(data: dict, expires_delta: timedelta = None):
#     to_encode = data.copy()
#     if expires_delta:
#         expire = datetime.now(timezone.utc) + expires_delta
#     else:
#         expire = datetime.now(timezone.utc) + timedelta(minutes=30)
#     to_encode.update({"exp": expire})
#     encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
#     return encoded_jwt

# # login api to generate token
# @app.post("/login/")
# def login(username: str, password: str):
#     if username == "suleman" and password == "password":
#         access_token_expires = timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
#         access_token = create_access_token(data={"sub": username}, expires_delta=access_token_expires)
#         return {"access_token": access_token, "token_type": "bearer"}
#     else:
#         raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid credentials")
    
# # verify token
# def verify_token(x_token: str = Header(None)):
#     try:
#         payload = jwt.decode(x_token, SECRET_KEY, algorithms=[ALGORITHM])
#         username: str = payload.get("sub")
#         if username is None:
#             raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid token")
#         return {"username": username}
#     except JWTError:
#         raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid token")
    
# # protected endpoint
# @app.get("/protected/")
# def protected_route(user: dict = Depends(verify_token)):
#     return {
#         "message": "successfully accessed protected route.",
#         "user": user,
#         "expires_in": f"{ACCESS_TOKEN_EXPIRE_MINUTES} minutes"
#     }

# ================= OAuth + jwt Authentication ====================== #

# from fastapi import FastAPI, Depends, HTTPException
# from jose import jwt, JWTError
# from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
# from datetime import datetime, timedelta, timezone
# from passlib.context import CryptContext

# app = FastAPI()

# #jwt configuration

# SECRET_KEY = "jsdhfsdkjf@#$#$%&*()_+"
# ALGORITHM = "HS256"
# ACCESS_TOKEN_EXPIRE_MINUTES = 30

# # password hashing configuration setup
# pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

# #OAuth2 configuration setup
# oauth2_scheme = OAuth2PasswordBearer(tokenUrl="login")

# #Dummy user DB 

# fake_users_db = {
#     "suleman": {
#         "username": "suleman",
#         "hashed_password": pwd_context.hash("password"),
#     }
# }

# #Hash Password
# def hash_password(password: str):
#     return pwd_context.hash(password)

# #verify Password
# def verify_password(plain_password, hashed_password):
#     return pwd_context.verify(plain_password, hashed_password)

# # create access token
# def create_access_token(data: dict, expires_delta: timedelta = None):
#     to_encode = data.copy()
#     if expires_delta:
#         expire = datetime.now(timezone.utc) + expires_delta
#     else:
#         expire = datetime.now(timezone.utc) + timedelta(minutes=30)
#     to_encode.update({"exp": expire})
#     encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
#     return encoded_jwt

# # login api to generate token OAuth Form
# @app.post("/login/")
# def login(form_data: OAuth2PasswordRequestForm = Depends()):
#     user = fake_users_db.get(form_data.username)
#     if not user or not verify_password(form_data.password, user["hashed_password"]):
#         raise HTTPException(status_code=400, detail="Incorrect username or password")
    
#     access_token_expires = timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
#     access_token = create_access_token(data={"sub": user["username"]}, expires_delta=access_token_expires)
#     return {"access_token": access_token, "token_type": "bearer", "username": user["username"]}
    
# # verify token
# def verify_token(token: str = Depends(oauth2_scheme)):
#     try:
#         payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
#         username: str = payload.get("sub")
#         if username is None:
#             raise HTTPException(status_code=401, detail="Invalid token")
#         return {"username": username}
#     except jwt.JWTError:
#         raise HTTPException(status_code=401, detail="Invalid token")
    
    
# # protected endpoint
# @app.get("/protected/")
# def protected_route(user: dict = Depends(verify_token)):
#     return {
#         "message": "successfully accessed protected route.",
#         "user": user,
#         "expires_in": f"{ACCESS_TOKEN_EXPIRE_MINUTES} minutes"
#     }


# ================= File Upload ====================== #
# from fastapi import FastAPI, File, UploadFile, HTTPException,Request
# from fastapi.staticfiles import StaticFiles
# import os
# import shutil

# app = FastAPI()

# #step 1 Ensure the upload directory exists
# UPLOAD_DIR = "uploads"
# os.makedirs(UPLOAD_DIR, exist_ok=True)

# #step 2 Static file setup
# app.mount("/uploads", StaticFiles(directory=UPLOAD_DIR), name="files")

# #step 3 File upload endpoint
# @app.post("/upload/")
# async def upload_file(file: UploadFile = File(...)):
#     file_location = os.path.join(UPLOAD_DIR, file.filename)
#     if not file.filename:
#         raise HTTPException(status_code=400, detail="No file uploaded")
#     with open(file_location, "wb") as buffer:
#         shutil.copyfileobj(file.file, buffer)
#     return {"message": "File uploaded successfully", "filename": file.filename}


# # step 4 file get endpoint
# @app.get("/files/{filename}")
# async def get_file(filename: str, request: Request):
#     file_location = os.path.join(UPLOAD_DIR, filename)
#     base_url = str(request.base_url).rstrip("/")
#     if not os.path.exists(file_location):
#         raise HTTPException(status_code=404, detail="File not found")
#     return {"message": "File retrieved successfully", "filename": filename, "file_path": f"{base_url}/{UPLOAD_DIR}/{filename}"}

# @app.get("/")
# def home():
#     return {"message": "Hello, World! Welcome to FastAPI."}


# ================= CORS ====================== #

# from fastapi import FastAPI
# from fastapi.middleware.cors import CORSMiddleware

# app = FastAPI()

# # Allowed Origin 
# origins = [
#     "http://localhost:8080"
# ]

# app.add_middleware(
#     CORSMiddleware,
#     allow_origins= origins,
#     allow_credentials=True,
#     allow_methods=["*"],
#     allow_headers=["*"]
# )

# @app.get("/")
# def home():
#     return {
#         "message": "CORS Enable API"
#     }



# ================= Environment Variables ====================== #

# from fastapi import FastAPI
# from fastapi.middleware.cors import CORSMiddleware
# # import os
# # from dotenv import load_dotenv 
# from config import Settings

# app = FastAPI()

# # load_dotenv()

# # origins = os.getenv("ORIGINS")
# origins = Settings.origins

# app.add_middleware(
#     CORSMiddleware,
#     allow_origins= origins,
#     allow_credentials=True,
#     allow_methods=["*"],
#     allow_headers=["*"]
# )

# @app.get("/")
# def home():
#     return {
#         "message": "CORS Enable API"
#     }


# ================= Testing apis using pytest + Fast api ====================== #
# from fastapi import FastAPI


# app = FastAPI()

# @app.get("/")
# def home():
#     return {"message": "Hello, World! Welcome to FastAPI."}

# @app.get("/add")
# def add(a: int, b: int):
#         return {"result": a + b}

# ================ Third Party API Integration + Requests Library ================ #
# from fastapi import FastAPI
# import requests

# app = FastAPI()

# # get all data
# @app.get("/posts")
# def get_external_posts():
#     url = "https://jsonplaceholder.typicode.com/posts"
#     response = requests.get(url)
#     posts = response.json()
#     return {"posts": posts}

# # get sing data
# @app.get("/posts/{post_id}")
# def get_external_post(post_id: int):
#     url = f"https://jsonplaceholder.typicode.com/posts/{post_id}"
#     response = requests.get(url)
#     if response.status_code == 200:
#         post = response.json()
#         return {"post": post}
#     else:
#         return {"message": "Post not found"}



# ================ Web Crawling + Requests + BeautifulSoup ================ #
# from fastapi import FastAPI
# import requests
# from bs4 import BeautifulSoup

# app = FastAPI()

# @app.get("/news")
# def get_news():
#     url = "https://edition.cnn.com/"
#     response = requests.get(url)
#     soup = BeautifulSoup(response.text, "html.parser")
#     title = []
#     for item in soup.find_all("li", class_="container_lead-plus-headlines__selected"):
#         title.append(item.text)
#         return {
#             "news" : title[:5]
#         }
# #     title = soup.title.string if soup.title else "No title found"
# #     return {"title": title}


# ================ Pagination ================ #
# from fastapi import FastAPI
# import requests
# from bs4 import BeautifulSoup

# app = FastAPI()

# @app.get("/news")
# def get_news(page: int = 1 , limit: int = 10):
#     url = "https://www.express.pk/khas-khabrain"
    
#     headers = {
#         "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
#         "Accept-Language": "en-US,en;q=0.9,ur;q=0.8",
#     }

#     try:
#         response = requests.get(url, headers=headers, timeout=30)
#         soup = BeautifulSoup(response.text, "html.parser")
        
#         titles = []
        
#         # CSS Selector سے تمام h3 ٹیگز نکالیں جو related-content-lists کے اندر ہیں
#         headlines = soup.select("ul.related-content-lists h3")
        
#         for h3 in headlines:
#             text = h3.get_text(strip=True)
#             if text and text not in titles:
#                 titles.append(text)
                
#         # اگر فہرست اب بھی خالی ہے تو عام h3 یا h2 تلاش کریں (Fallback)
#         if not titles:
#             for h in soup.find_all(["h2", "h3"]):
#                 text = h.get_text(strip=True)
#                 if text and len(text) > 15:  # محض سرخیاں نکالنے کے لیے
#                     titles.append(text)

#         # Pagination logic
#         start_index = (page - 1) * limit   # 1-1 * 10 = 0
#         end_index = start_index + limit    # 0+ 10 = 10
#         data = titles[start_index:end_index]

#         return {
#             "status": "success",
#             "total_found": len(titles),
#             "news": data
#         }

#     except Exception as e:
#         return {"status": "error", "message": str(e)}



# ================ Caching Explained  ================ #
# from fastapi import FastAPI, Query
# import requests
# from bs4 import BeautifulSoup
# import time

# app = FastAPI()

# # Global cache variables
# cache_data = []
# last_fetch = 0  # اسپیلنگ درست کر دی گئی ہے (last_ftech -> last_fetch)
# CACHE_DURATION = 60  # کیچ کا دورانیہ (سیکنڈز میں)

# @app.get("/news")
# def get_news(
#     page: int = Query(default=1, ge=1, description="Page number"),
#     limit: int = Query(default=5, ge=1, le=20, description="Items per page")
# ):

#     start_time = time.time()

#     global cache_data, last_fetch
    
#     current_time = time.time()
    
#     # 1. اگر کیچ کا وقت (60 سیکنڈ) گزر چکا ہے یا کیچ خالی ہے تو نیا ڈیٹا سکریپ کریں
#     if current_time - last_fetch > CACHE_DURATION or not cache_data:
#         print("Scraping fresh news from express.pk...")
#         url = "https://www.express.pk/khas-khabrain"
        
#         headers = {
#             "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
#             "Accept-Language": "en-US,en;q=0.9,ur;q=0.8",
#         }

#         try:
#             response = requests.get(url, headers=headers, timeout=15)
#             soup = BeautifulSoup(response.text, "html.parser")
            
#             titles = []
            
#             # CSS Selector سے تمام h3 ٹیگز نکالیں
#             headlines = soup.select("ul.related-content-lists h3")
            
#             for h3 in headlines:
#                 text = h3.get_text(strip=True)
#                 if text and text not in titles:
#                     titles.append(text)
                    
#             # Fallback: اگر پہلی لسٹ خالی ہے تو عمومی سرخیاں نکالیں
#             if not titles:
#                 for h in soup.find_all(["h2", "h3"]):
#                     text = h.get_text(strip=True)
#                     if text and len(text) > 15 and text not in titles:
#                         titles.append(text)

#             # اگر ڈیٹا کامیابی سے مل جائے تو کیچ اپڈیٹ کریں
#             if titles:
#                 cache_data = titles
#                 last_fetch = current_time

#         except Exception as e:
#             # اگر سکریپنگ میں ایرر آئے اور پرانا کیچ موجود ہو تو وہی کیچ استعمال کریں
#             if not cache_data:
#                 return {"status": "error", "message": str(e)}

#     else:
#         print("Serving news from Cache...")

#     # 2. Pagination Logic (کیچ کیے گئے ڈیٹا پر پاجینیشن کا اطلاق)
#     start_index = (page - 1) * limit
#     end_index = start_index + limit
#     paginated_news = cache_data[start_index:end_index]

#     # total time caluction
#     end_time = time.time()
#     time_taken_seconds = round(end_time - start_time, 4)
#     time_taken_ms = round((end_time - start_time) * 1000, 2)

#     return {
#         "status": "success",
#         "cached": (current_time - last_fetch <= CACHE_DURATION),
#         "current_page": page,
#         "limit": limit,
#         "total_news_found": len(cache_data),
#         "news": paginated_news,
#         "time_taken": {
#             "seconds": time_taken_seconds,
#             "milliseconds": time_taken_ms
#         }
#     }



# ================ Rate Limiting using slow api library ================ #
# from fastapi import FastAPI, Request
# from slowapi import Limiter
# from slowapi.util import get_remote_address
# from slowapi.errors import RateLimitExceeded
# from fastapi.responses import JSONResponse

# app = FastAPI()


# # limiter setup
# limiter = Limiter(key_func=get_remote_address)
# app.state.limiter = limiter

# # Error handler for rate limit exceeded
# @app.exception_handler(RateLimitExceeded)
# def rate_limit_exceeded_handler(request: Request, exc: RateLimitExceeded):
#     return JSONResponse(
#         status_code=429,
#         content={"message": "Too Many Requests."}
#     )

# # Rate limited endpoint
# @app.get("/data")
# @limiter.limit("5/minute")  # Limit to 5 requests per minute
# def get_data(request: Request):
#     return {"message": "success."}


# working with posgresql database
from fastapi import FastAPI, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from database import SessionLocal, Base, engine
import models,schemas
from  auth import create_token, verify_token

models.Base.metadata.create_all(bind=engine)

app = FastAPI()

# Dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
# login api to generate token
@app.post("/login/")
# def login(username: str, password: str, db: Session = Depends(get_db)):
#     user = db.query(models.User).filter(models.User.username == username).first()
#     if not user or user.password != password:
#         raise HTTPException(status_code=400, detail="Incorrect username or password")
#     access_token = create_access_token(data={"user_id": user.id})
#     return {"access_token": access_token, "token_type": "bearer"}
def login():
    return {
        "access_token" : create_token({"user":"admin"}),
        "token_type" : "bearer",
    }

# create blog (protected route) 
@app.post("/create-blog/", response_model=schemas.BlogResponse)
def create_blog(blog: schemas.BlogCreate, db: Session = Depends(get_db), user = Depends(verify_token)):
    new_blog = models.Blog(title=blog.title, body=blog.body, user_id=blog.user_id)
    db.add(new_blog)
    db.commit()
    db.refresh(new_blog)
    return new_blog

# Get all blogs (paginated)
@app.get("/blogs/", response_model=schemas.BlogsPage, dependencies=[Depends(verify_token)])
def get_blogs(page: int = 1, limit: int = 2, search: str = Query(default=""), db: Session = Depends(get_db)):
    query = db.query(models.Blog)
    if search:
        query = query.filter(models.Blog.title.ilike(f"%{search}%"))
    # compute totals and page slice (keeping your original logic)
    total_count = query.count()
    start = (page - 1) * limit
    blogs = query.offset(start).limit(limit).all()

    return {
        "blogs": blogs,
        "total_count": total_count,
        "page": page,
        "limit": limit
    }

# read one blog
@app.get("/blogs/{blog_id}", response_model=schemas.BlogResponse)
def get_blog(blog_id: int, db: Session = Depends(get_db)):
    blog = db.query(models.Blog).filter(models.Blog.id == blog_id).first()
    if not blog:
        raise HTTPException(status_code=404, detail="Blog not found")
    return blog

# update blog
@app.put("/blogs/{blog_id}", response_model=schemas.BlogResponse)
def update_blog(blog_id: int, title: str = None, body: str = None, user_id: int = None, db: Session = Depends(get_db)):
    blog = db.query(models.Blog).filter(models.Blog.id == blog_id).first()
    if not blog:
        raise HTTPException(status_code=404, detail="Blog not found")
    if title:
        blog.title = title
    if body:
        blog.body = body
    if user_id:
        blog.user_id = user_id
    db.commit()
    db.refresh(blog)
    return blog

# delete blog
@app.delete("/blogs/{blog_id}")
def delete_blog(blog_id: int, db: Session = Depends(lambda: SessionLocal())):
    blog = db.query(models.Blog).filter(models.Blog.id == blog_id).first()
    if not blog:
        raise HTTPException(status_code=404, detail="Blog not found")
    db.delete(blog)
    db.commit()
    return {"message": "Blog deleted successfully."}