from rest_framework.views import exception_handler
from rest_framework.response import Response
from rest_framework import status


def custom_exception_handler(exc, context):
    response = exception_handler(exc, context)

    if response is not None:
        return Response(
            {
                "ok": False,
                "error": {
                    "code": "VALIDATION_ERROR",
                    "message": "Revisa los datos enviados.",
                    "details": response.data,
                }
            },
            status=response.status_code,
        )

    return Response(
        {
            "ok": False,
            "error": {
                "code": "SERVER_ERROR",
                "message": "Ocurrió un error inesperado.",
                "details": str(exc),
            }
        },
        status=status.HTTP_500_INTERNAL_SERVER_ERROR,
    )