from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware
from .routers import auth, tasks , users
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
import os



app=FastAPI()

app.mount("/static", StaticFiles(directory="static"), name="static")

origins = ['*'] 
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],  
    allow_headers=["*"],
)


app.include_router(auth.router)
app.include_router(tasks.router)
app.include_router(users.router)




@app.get("/", include_in_schema=False)
async def read_index():
    current_dir = os.path.dirname(os.path.realpath(__file__))
    static_path = os.path.join(current_dir, "..", "static", "index.html")
    return FileResponse(static_path)
