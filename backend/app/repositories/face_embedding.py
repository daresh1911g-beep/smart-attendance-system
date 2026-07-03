from sqlalchemy.ext.asyncio import AsyncSession

from app.models.face_embedding import FaceEmbedding
from app.repositories.base import BaseRepository


class FaceEmbeddingRepository(BaseRepository):
    def __init__(self, session: AsyncSession) -> None:
        super().__init__(FaceEmbedding, session)
