from rest_framework.views import exception_handler
from rest_framework.response import Response
from rest_framework import status
import logging

logger = logging.getLogger(__name__)


def custom_exception_handler(exc, context):
    """
    Custom exception handler for standardized error responses.
    """
    # Call REST framework's default exception handler first
    response = exception_handler(exc, context)

    # If response is None, it means the exception was not handled by REST framework
    if response is None:
        # Handle specific exceptions with custom responses
        if hasattr(exc, 'status_code'):
            status_code = exc.status_code
        else:
            status_code = status.HTTP_500_INTERNAL_SERVER_ERROR

        # Map common exceptions to appropriate status codes
        if status_code == status.HTTP_400_BAD_REQUEST:
            return Response({
                "status": "fail",
                "code": status.HTTP_400_BAD_REQUEST,
                "message": "Bad Request - Request data is malformed or invalid",
                "data": None
            }, status=status.HTTP_400_BAD_REQUEST)
        elif status_code == status.HTTP_401_UNAUTHORIZED:
            return Response({
                "status": "fail",
                "code": status.HTTP_401_UNAUTHORIZED,
                "message": "Unauthorized - Authentication required",
                "data": None
            }, status=status.HTTP_401_UNAUTHORIZED)
        elif status_code == status.HTTP_403_FORBIDDEN:
            return Response({
                "status": "fail",
                "code": status.HTTP_403_FORBIDDEN,
                "message": "Forbidden - Insufficient permissions",
                "data": None
            }, status=status.HTTP_403_FORBIDDEN)
        elif status_code == status.HTTP_404_NOT_FOUND:
            return Response({
                "status": "fail",
                "code": status.HTTP_404_NOT_FOUND,
                "message": "Not Found - Resource does not exist",
                "data": None
            }, status=status.HTTP_404_NOT_FOUND)
        elif status_code == status.HTTP_500_INTERNAL_SERVER_ERROR:
            return Response({
                "status": "fail",
                "code": status.HTTP_500_INTERNAL_SERVER_ERROR,
                "message": "Internal Server Error - Something went wrong",
                "data": None
            }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
        elif status_code == status.HTTP_503_SERVICE_UNAVAILABLE:
            return Response({
                "status": "fail",
                "code": status.HTTP_503_SERVICE_UNAVAILABLE,
                "message": "Service Unavailable - Database unreachable",
                "data": None
            }, status=status.HTTP_503_SERVICE_UNAVAILABLE)
        else:
            # For any other unhandled exceptions, return a generic error
            return Response({
                "status": "fail",
                "code": status.HTTP_500_INTERNAL_SERVER_ERROR,
                "message": "Internal Server Error",
                "data": None
            }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

    # Handle specific error types with custom messages
    if response.status_code == status.HTTP_400_BAD_REQUEST:
        response.data = {
            "status": "fail",
            "code": status.HTTP_400_BAD_REQUEST,
            "message": "Bad Request - Request data is malformed or invalid",
            "data": None
        }
    elif response.status_code == status.HTTP_401_UNAUTHORIZED:
        response.data = {
            "status": "fail",
            "code": status.HTTP_401_UNAUTHORIZED,
            "message": "Unauthorized - Authentication required",
            "data": None
        }
    elif response.status_code == status.HTTP_403_FORBIDDEN:
        response.data = {
            "status": "fail",
            "code": status.HTTP_403_FORBIDDEN,
            "message": "Forbidden - Insufficient permissions",
            "data": None
        }
    elif response.status_code == status.HTTP_404_NOT_FOUND:
        response.data = {
            "status": "fail",
            "code": status.HTTP_404_NOT_FOUND,
            "message": "Not Found - Resource does not exist",
            "data": None
        }
    elif response.status_code == status.HTTP_500_INTERNAL_SERVER_ERROR:
        response.data = {
            "status": "fail",
            "code": status.HTTP_500_INTERNAL_SERVER_ERROR,
            "message": "Internal Server Error - Something went wrong",
            "data": None
        }
    elif response.status_code == status.HTTP_503_SERVICE_UNAVAILABLE:
        response.data = {
            "status": "fail",
            "code": status.HTTP_503_SERVICE_UNAVAILABLE,
            "message": "Service Unavailable - Database unreachable",
            "data": None
        }

    return response