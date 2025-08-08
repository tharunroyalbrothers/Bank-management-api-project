from rest_framework.views import exception_handler
from rest_framework.exceptions import NotAuthenticated

def custom_exception_handler(exc, context):
    response = exception_handler(exc, context)

    if isinstance(exc, NotAuthenticated):
        if response is not None:
            response.data = {'message': 'Please ask admin to login before performing this action.'}
            
    return response
