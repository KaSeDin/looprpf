from datetime import datetime
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field

class RoleCreate(BaseModel):
    name: str = Field(min_length=1, max_length=30)
    created_by: UUID | None = None

class RoleResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: UUID
    name: str
    created_by: UUID | None
    created_at: datetime
    updated_at: datetime
    is_active: bool