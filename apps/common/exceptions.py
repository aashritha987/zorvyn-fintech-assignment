from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import exception_handler


def api_exception_handler(exc, context):
    response = exception_handler(exc, context)
    if response is None:
        return Response(
            {
                "message": "An unexpected error occurred.",
                "details": "Please contact support or try again later.",
            },
            status=status.HTTP_500_INTERNAL_SERVER_ERROR,
        )

    if isinstance(response.data, dict):
        response.data = {
            "message": "Request could not be processed.",
            "errors": response.data,
        }
    return response
