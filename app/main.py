from fastapi import FastAPI

from elastic_transport import ConnectionError, ConnectionTimeout
from elasticsearch.exceptions import NotFoundError

from app.routes.employee import router as employee_router

from app.exceptions.handlers import (
    connection_timeout_handler,
    connection_error_handler,
    not_found_handler,
    generic_exception_handler,
)

app = FastAPI()

app.include_router(employee_router)

app.add_exception_handler(ConnectionTimeout, connection_timeout_handler)
app.add_exception_handler(ConnectionError, connection_error_handler)
app.add_exception_handler(NotFoundError, not_found_handler)
app.add_exception_handler(Exception, generic_exception_handler)


@app.get("/")
def home():
    return {"message": "Employee API is running"}