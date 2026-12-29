import httpx
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from starlette.exceptions import HTTPException

from schemas.common import error


def add_error_handlers(app):
    @app.exception_handler(HTTPException)
    def http_error(request, exc):
        return JSONResponse(error(exc.detail, exc.status_code), exc.status_code)

    @app.exception_handler(RequestValidationError)
    def input_error(request, exc):
        first = exc.errors()[0]
        message = f"{first['loc'][-1]}: {first['msg']}"
        return JSONResponse(error(message, 422), 422)

    @app.exception_handler(httpx.HTTPError)
    def ollama_error(request, exc):
        return JSONResponse(error("AI service is not available", 502), 502)

    @app.exception_handler(Exception)
    def server_error(request, exc):
        return JSONResponse(error("Something went wrong", 500), 500)