from threading import Event

from fastapi import FastAPI
from fastapi import Request

from fastapi.responses import HTMLResponse
from fastapi.responses import JSONResponse

from fastapi.templating import Jinja2Templates


class AuthState:

    def __init__(self):
        self.completed = Event()
        self.access_token = None


def create_app(
    create_link_token_callback,
    exchange_public_token_callback,
    state: AuthState
):

    app = FastAPI()

    templates = Jinja2Templates(
        directory="templates"
    )

    @app.get("/", response_class=HTMLResponse)
    async def index(request: Request):

        link_token = create_link_token_callback()

        return templates.TemplateResponse(
            request,
            "link.html",
            {
                "request": request,
                "link_token": link_token
            }
        )

    @app.post("/exchange-token")
    async def exchange_token(payload: dict):

        public_token = payload["publicToken"]

        access_token = (
            exchange_public_token_callback(
                public_token
            )
        )

        state.access_token = access_token
        state.completed.set()

        return JSONResponse(
            {
                "status": "success",
                "access_token": access_token
            }
        )

    return app