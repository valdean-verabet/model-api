from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError
from starlette.exceptions import HTTPException as StarletteHTTPException

def register_error_handlers(app: FastAPI):
    @app.exception_handler(StarletteHTTPException)
    async def http_exception_handler(request: Request, exc: StarletteHTTPException):
        # 404 Not Found customizado
        if exc.status_code == 404:
            return JSONResponse(
                status_code=404,
                content={"error": "Not Found", "detail": exc.detail or f"Rota {request.url.path} não encontrada"}
            )
        # 405 Method Not Allowed customizado
        if exc.status_code == 405:
            return JSONResponse(
                status_code=405,
                content={"error": "Method Not Allowed", "detail": f"Método {request.method} não permitido para {request.url.path}"}
            )
        # 401 Unauthorized
        if exc.status_code == 401:
            return JSONResponse(
                status_code=401,
                content={"error": "Unauthorized", "detail": exc.detail or "Não autorizado"}
            )
        # 403 Forbidden
        if exc.status_code == 403:
            return JSONResponse(
                status_code=403,
                content={"error": "Forbidden", "detail": exc.detail or "Acesso proibido"}
            )
        # Outros erros HTTP
        return JSONResponse(
            status_code=exc.status_code,
            content={"error": exc.detail or "Erro HTTP"}
        )

    @app.exception_handler(RequestValidationError)
    async def validation_exception_handler(request: Request, exc: RequestValidationError):
        return JSONResponse(
            status_code=422,
            content={"error": "Validation Error", "detail": exc.errors()}
        )

    @app.exception_handler(Exception)
    async def generic_exception_handler(request: Request, exc: Exception):
        return JSONResponse(
            status_code=500,
            content={"error": "Internal Server Error", "detail": str(exc)}
        )

# Lista de erros padronizados:
# 400 Bad Request: Parâmetros inválidos ou malformados
# 401 Unauthorized: Não autorizado
# 403 Forbidden: Acesso proibido
# 404 Not Found: Rota ou recurso não encontrado
# 405 Method Not Allowed: Método HTTP não permitido
# 409 Conflict: Conflito de dados
# 422 Validation Error: Erro de validação de dados
# 500 Internal Server Error: Erro inesperado no servidor
