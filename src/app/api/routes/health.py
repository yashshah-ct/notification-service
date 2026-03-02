from fastapi import APIRouter
from fastapi.responses import HTMLResponse

router = APIRouter(tags=["health"])


@router.get("/health")
async def health():
    return {"status": "healthy"}


@router.get("/internal/notifications/{notification_id}", response_class=HTMLResponse)
async def view_notification(notification_id: str):
    from app.db.session import async_session_factory
    from app.models.notification import NotificationLog
    from sqlalchemy import select

    async with async_session_factory() as session:
        result = await session.execute(select(NotificationLog).where(NotificationLog.id == notification_id))
        log = result.scalars().first()
        if not log:
            return "<html><body>Not found</body></html>"
        content = log.content or ""
        return f"<html><body><div>{content}</div></body></html>"
