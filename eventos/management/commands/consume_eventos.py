"""
Comando para ejecutar el consumidor de eventos Kafka
"""
import logging
from django.core.management.base import BaseCommand
from eventos.consumidor import ConsumidorEventos, KAFKA_AVAILABLE

logger = logging.getLogger('eventos')


class Command(BaseCommand):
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
        
        topics = [t.strip() for t in options['topics'].split(',')]
        
        self.stdout.write(self.style.SUCCESS(f'Iniciando consumidor con topics: {topics}'))
        
        consumidor = ConsumidorEventos()
        if consumidor.suscribirse(topics):
            consumidor.procesar_eventos()
        else:
            self.stdout.write(
                self.style.ERROR('Error inicializando consumidor de Kafka')
            )
