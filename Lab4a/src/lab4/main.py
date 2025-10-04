from fastapi import FastAPI, Request
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles

app = FastAPI()

# Mount the static directory to serve static files
app.mount("/static", StaticFiles(directory="static"), name="static")

# Initialize Jinja2Templates, pointing to the templates folder
templates = Jinja2Templates(directory="templates")

@app.get("/", name="home_page")
def home(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})

@app.get("/elibrary/book/list", name="browse_books")
def browse_books():
    # This is a placeholder for your browse books page
    # You can return a template or a JSON response here
    return {"message": "This is the browse books page."}