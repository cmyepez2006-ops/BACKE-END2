"""
Productor de eventos Kafka
Envía eventos cuando se crean/actualizan registros en el sistema
"""
import json
import logging
from django.conf import settings

logger = logging.getLogger('eventos')

try:
    from kafka import KafkaProducer
    from kafka.errors import KafkaError
    KAFKA_AVAILABLE = True
except ImportError:
    logger.warning("Kafka no disponible - Importación fallida")
    KAFKA_AVAILABLE = False


class ProductorEventos:
    """Clase para producir eventos en Kafka"""
    
    def __init__(self):
        """Inicializar productor de Kafka"""
        if not KAFKA_AVAILABLE:
            logger.warning("Kafka no está disponible - modo simulado")
            self.producer = None
            return
        
        try:
            self.producer = KafkaProducer(
                bootstrap_servers=settings.KAFKA_CONFIG['bootstrap.servers'].split(','),
                value_serializer=lambda v: json.dumps(v).encode('utf-8'),
                retries=3,
                acks='all'
            )
            logger.info("Productor Kafka inicializado correctamente")
        except Exception as e:
            logger.warning(f"Error inicializando Kafka: {str(e)} - Usando modo simulado")
            self.producer = None
    
    def enviar_evento(self, topic, datos):
        """
        Enviar evento a Kafka
        
        Args:
            topic: Nombre del topic
            datos: Datos del evento (dict)
        
        Returns:
            bool: True si se envió correctamente
        """
        if not self.producer:
            # Modo simulado - solo log
            logger.info(f"Evento simulado - Topic: {topic}, Datos: {datos}")
            return True
        
        try:
            # Agregar timestamp
            from datetime import datetime
            datos['timestamp'] = datetime.now().isoformat()
            
            future = self.producer.send(topic, datos)
            record_metadata = future.get(timeout=10)
            
            logger.info(
                f"Evento enviado a Kafka - "
                f"Topic: {record_metadata.topic}, "
                f"Partition: {record_metadata.partition}, "
                f"Offset: {record_metadata.offset}"
            )
            return True
            
        except Exception as e:
            logger.error(f"Error enviando evento a Kafka: {str(e)}", exc_info=True)
            return False
    
    def cerrar(self):
        """Cerrar conexión con Kafka"""
        if self.producer:
            self.producer.close()
            logger.info("Productor Kafka cerrado")


# Instancia global del productor
_productor = None


def obtener_productor():
    """Obtener instancia global del productor"""
    global _productor
    if _productor is None:
        _productor = ProductorEventos()
    return _productor


def enviar_evento_kafka(topic, datos):
    """
    Función auxiliar para enviar eventos a Kafka
    
    Args:
        topic: Nombre del topic
        datos: Datos del evento
    """
    productor = obtener_productor()
    return productor.enviar_evento(topic, datos)
