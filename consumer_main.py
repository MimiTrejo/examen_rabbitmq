import pika

from core.config import settings
from infrastructure.adapters.rabbitmq_event_publisher import decode_vacancy_event
from infrastructure.adapters.txt_portal_repository import TxtPortalRepository


def main() -> None:
    repository = TxtPortalRepository(settings.PORTAL_FILE)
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
    channel = connection.channel()
    channel.queue_declare(queue=settings.RABBITMQ_QUEUE, durable=True)

    def callback(ch, method, properties, body):  # noqa: ANN001
        event = decode_vacancy_event(body)
        repository.save_publication(event)
        ch.basic_ack(delivery_tag=method.delivery_tag)

    channel.basic_qos(prefetch_count=1)
    channel.basic_consume(queue=settings.RABBITMQ_QUEUE, on_message_callback=callback)

    print(f"Consumidor escuchando cola {settings.RABBITMQ_QUEUE}")
    try:
        channel.start_consuming()
    finally:
        connection.close()


if __name__ == "__main__":
    main()
