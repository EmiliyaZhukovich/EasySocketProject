from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from app.api.router_page import router as router_page
from app.api.router_socket import router as router_socket
import uvicorn

app = FastAPI()

app.mount('/static', StaticFiles(directory='app/static'), 'static')
app.include_router(router_socket)
app.include_router(router_page)

if __name__=="__main__":
    uvicorn.run("main:app", reload=True, host='localhost', port=8000)
