from aio_pika import Channel, Connection, ExchangeType

from app.core.config import settings


async def get_connection() -> Connection:
    return await aio_pika.connect_robust(settings.rabbitmq_url)


async def get_channel(connection: Connection) -> Channel:
    return await connection.channel()


async def consume_user_created(channel: Channel, handler):
    exchange = await channel.declare_exchange("user.events", ExchangeType.TOPIC, durable=True)
    queue = await channel.declare_queue("notification_service_user_created", durable=True)
    await queue.bind(exchange, routing_key="user.created")
    await channel.set_qos(prefetch_count=1)
    await queue.consume(handler)


async def consume_order_created(channel: Channel, handler):
    exchange = await channel.declare_exchange("order.events", ExchangeType.TOPIC, durable=True)
    queue = await channel.declare_queue("notification_service_order_created", durable=True)
    await queue.bind(exchange, routing_key="order.created")
    await channel.set_qos(prefetch_count=1)
    await queue.consume(handler)
