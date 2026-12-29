from typing import Any, Generic, Literal, TypeVar

from pydantic import BaseModel

T = TypeVar("T")


class ApiResponse(BaseModel, Generic[T]):
    status: Literal["success", "error"]
    statusCode: int
    message: str
    data: list[T]


def success(data, message, status_code=200):
    if data is None:
        data = []

    if not isinstance(data, list):
        data = [data]

    return {
        "status": "success",
        "statusCode": status_code,
        "message": message,
        "data": data,
    }


def error(message, status_code):
    return {
        "status": "error",
        "statusCode": status_code,
        "message": message,
        "data": [],
    }