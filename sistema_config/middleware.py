"""
Middleware personalizado para manejo de errores y logging
"""
import logging
from django.http import JsonResponse
from django.utils.deprecation import MiddlewareMixin
from django.conf import settings

logger = logging.getLogger('django')


class ErrorHandlingMiddleware(MiddlewareMixin):
    """Middleware para manejar errores globales"""
    
    def process_exception(self, request, exception):
        """Procesa excepciones no capturadas"""
        logger.error(
            f"Error en {request.method} {request.path}: {str(exception)}",
            exc_info=True,
            extra={
                'status_code': 500,
                'request_method': request.method,
                'request_path': request.path,
            }
        )
        
        # Si es una request de API, retornar JSON
        if request.path.startswith('/api/'):
            return JsonResponse(
                {
                    'error': 'Error interno del servidor',
                    'status': 500,
                    'message': str(exception) if settings.DEBUG else 'Error interno del servidor'
                },
                status=500
            )
        
        return None
