"""
Consumidor de eventos Kafka
Escucha eventos y los procesa guardándolos en LogEventos
"""
import json
import logging
from datetime import datetime
from django.conf import settings
from django.core.management.base import BaseCommand
from core.models import LogEventos

logger = logging.getLogger('eventos')

try:
    from kafka import KafkaConsumer
    from kafka.errors import KafkaError
    KAFKA_AVAILABLE = True
except ImportError:
    logger.warning("Kafka no disponible - Importación fallida")
    KAFKA_AVAILABLE = False


class ConsumidorEventos:
    """Clase para consumir eventos de Kafka"""
    
    def __init__(self):
        """Inicializar consumidor de Kafka"""
        if not KAFKA_AVAILABLE:
            logger.warning("Kafka no está disponible")
            self.consumer = None
            return
        
        try:
            self.consumer = KafkaConsumer(
                bootstrap_servers=settings.KAFKA_CONFIG['bootstrap.servers'].split(','),
                group_id=settings.KAFKA_CONFIG['group.id'],
                auto_offset_reset=settings.KAFKA_CONFIG['auto.offset.reset'],
                value_deserializer=lambda m: json.loads(m.decode('utf-8')),
                consumer_timeout_ms=1000
            )
            logger.info("Consumidor Kafka inicializado correctamente")
        except Exception as e:
            logger.warning(f"Error inicializando Kafka Consumer: {str(e)}")
            self.consumer = None
    
    def suscribirse(self, topics):
        """
        Suscribirse a topics de Kafka
        
        Args:
            topics: Lista de topics a escuchar
        """
        if not self.consumer:
            logger.error("Consumidor Kafka no inicializado")
            return False
        
        try:
            self.consumer.subscribe(topics)
            logger.info(f"Suscrito a topics: {topics}")
            return True
        except Exception as e:
            logger.error(f"Error suscribiéndose a topics: {str(e)}")
            return False
    
    def procesar_eventos(self):
        """Procesar eventos continuamente"""
        if not self.consumer:
            logger.error("Consumidor Kafka no inicializado")
            return
        
        logger.info("Iniciando procesamiento de eventos...")
        
        try:
            for mensaje in self.consumer:
                try:
                    self.procesar_mensaje(mensaje)
                except Exception as e:
                    logger.error(f"Error procesando mensaje: {str(e)}", exc_info=True)
        except KeyboardInterrupt:
            logger.info("Consumidor interrumpido por el usuario")
        except Exception as e:
            logger.error(f"Error en consumidor: {str(e)}", exc_info=True)
        finally:
            self.cerrar()
    
    def procesar_mensaje(self, mensaje):
        """
        Procesar un mensaje de Kafka y guardarlo en BD
        
        Args:
            mensaje: Mensaje de Kafka
        """
        try:
            datos = mensaje.value
            topic = mensaje.topic
            
            logger.info(f"Procesando evento del topic {topic}: {datos}")
            
            # Mapear topic a tipo de evento
            tipo_evento = datos.get('tipo', 'evento')
            
            # Crear registro en LogEventos
            log = LogEventos.objects.create(
                tipo=tipo_evento,
                estado='procesado',
                datos=datos,
                mensaje=f"Evento procesado desde Kafka topic: {topic}",
                fecha_procesamiento=datetime.now()
            )
            
            logger.info(f"Evento guardado en BD: LogEventos #{log.id}")
            
            # Aquí se pueden agregar lógicas adicionales según el tipo de evento
            self.procesar_segun_tipo(tipo_evento, datos)
            
        except Exception as e:
            logger.error(f"Error procesando mensaje de Kafka: {str(e)}", exc_info=True)
            
            # Guardar como error
            LogEventos.objects.create(
                tipo='error',
                estado='error',
                datos=mensaje.value,
                mensaje='Error procesando evento de Kafka',
                error_mensaje=str(e),
                fecha_procesamiento=datetime.now()
            )
    
    def procesar_segun_tipo(self, tipo_evento, datos):
        """
        Procesar eventos según su tipo
        
        Args:
            tipo_evento: Tipo del evento
            datos: Datos del evento
        """
        if tipo_evento == 'cliente_creado':
            logger.info(f"Cliente creado: {datos.get('cliente_id')}")
        
        elif tipo_evento == 'cliente_actualizado':
            logger.info(f"Cliente actualizado: {datos.get('cliente_id')}")
        
        elif tipo_evento == 'producto_creado':
            logger.info(f"Producto creado: {datos.get('producto_id')}")
        
        elif tipo_evento == 'orden_creada':
            logger.info(f"Orden creada: {datos.get('orden_id')}")
    
    def cerrar(self):
        """Cerrar conexión con Kafka"""
        if self.consumer:
            self.consumer.close()
            logger.info("Consumidor Kafka cerrado")


class Command(BaseCommand):
    """Comando Django para ejecutar el consumidor de eventos"""
    
    help = 'Ejecuta el consumidor de eventos de Kafka'
    
    def add_arguments(self, parser):
        parser.add_argument(
            '--topics',
            type=str,
            default='clientes-topic,productos-topic,ordenes-topic,eventos-topic',
            help='Topics de Kafka a escuchar (separados por coma)'
        )
    
    def handle(self, *args, **options):
        if not KAFKA_AVAILABLE:
            self.stdout.write(
                self.style.ERROR('Kafka no está disponible en este entorno')
            )
            return
        
        topics = options['topics'].split(',')
        
        consumidor = ConsumidorEventos()
        if consumidor.suscribirse(topics):
            consumidor.procesar_eventos()
        else:
            self.stdout.write(
                self.style.ERROR('Error inicializando consumidor de Kafka')
            )
