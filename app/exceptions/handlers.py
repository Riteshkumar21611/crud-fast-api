from fastapi import Request
from fastapi.responses import JSONResponse

from elastic_transport import ConnectionError, ConnectionTimeout
from elasticsearch.exceptions import NotFoundError


async def connection_timeout_handler(request: Request, exc: ConnectionTimeout):
    return JSONResponse(
        status_code=504,
        content={
            "success": False,
            "message": "Elasticsearch connection timed out"
        }
    )


async def connection_error_handler(request: Request, exc: ConnectionError):
    return JSONResponse(
        status_code=503,
        content={
            "success": False,
            "message": "Unable to connect to Elasticsearch"
        }
    )


async def not_found_handler(request: Request, exc: NotFoundError):
    return JSONResponse(
        status_code=404,
        content={
            "success": False,
            "message": "Employee not found"
        }
    )


async def generic_exception_handler(request: Request, exc: Exception):
    return JSONResponse(
        status_code=500,
        content={
            "success": False,
            "message": str(exc)
        }
    )