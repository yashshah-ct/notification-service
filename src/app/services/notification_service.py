import uuid
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.notification import NotificationLog


async def send_mock_email(recipient: str, subject: str, body: str) -> bool:
    return True


async def log_notification(
    db: AsyncSession,
    event_type: str,
    payload: str,
    recipient: str | None,
    content: str | None,
) -> NotificationLog:
    log = NotificationLog(
        id=str(uuid.uuid4()),
        event_type=event_type,
        payload=payload,
        recipient=recipient,
        content=content,
    )
    db.add(log)
    await db.flush()
    await db.refresh(log)
    return log
