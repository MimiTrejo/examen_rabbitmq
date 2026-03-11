import json

import pika

from application.ports.event_publisher import VacancyEventPublisherPort
from core.config import settings
from domain.vacancy import VacancyEvent


class RabbitMQVacancyEventPublisher(VacancyEventPublisherPort):
    def publish_vacancy_created(self, event: VacancyEvent) -> None:
        credentials = pika.PlainCredentials(
            settings.RABBITMQ_USER,
            settings.RABBITMQ_PASSWORD,
        )
        connection = pika.BlockingConnection(
            pika.ConnectionParameters(
                host=settings.RABBITMQ_HOST,
                port=settings.RABBITMQ_PORT,
                credentials=credentials,
            )
        )
        try:
            channel = connection.channel()
            channel.queue_declare(queue=settings.RABBITMQ_QUEUE, durable=True)
            channel.basic_publish(
                exchange="",
                routing_key=settings.RABBITMQ_QUEUE,
                body=event.model_dump_json(),
                properties=pika.BasicProperties(delivery_mode=2),
            )
        finally:
            connection.close()


def decode_vacancy_event(body: bytes) -> VacancyEvent:
    payload = json.loads(body.decode("utf-8"))
    return VacancyEvent.model_validate(payload)
