from datetime import datetime
from enum import Enum
from uuid import UUID, uuid4
import exceptions.exceptions as exc
from sqlalchemy import (
    Boolean,
    DateTime,
    Enum as ORMEnum,
    String,
    Uuid,
    Integer,
    func
)
from sqlalchemy.orm import Mapped, mapped_column

from components.base import Base


class RFPStage(str, Enum):
    BRIEF = "Brief"
    WORKSPACE = "Workspace"
    CLOSED = "Closed"


class RFPStatus(str, Enum):
    PENDING = "Pending"
    DONE = "Done"


class RFPOutcome(str, Enum):
    WON = "Won"
    LOST = "Lost"
    EMPTY = "Empty"


class Rfp(Base):
    __tablename__ = "rfps"
    __table_args__ = ()

    id: Mapped[UUID] = mapped_column(
        Uuid(as_uuid=True),
        primary_key=True,
        default=uuid4,
    )
    code: Mapped[str] = mapped_column(String(30), nullable=False)
    title: Mapped[str] = mapped_column(String(254), unique=True, nullable=False)
    client_name: Mapped[str] = mapped_column(String(60), nullable=False)
    industry: Mapped[str] = mapped_column(String(30), nullable=False)
    stage: Mapped[RFPStage] = mapped_column(
        ORMEnum(RFPStage),nullable=False,default=RFPStage.WORKSPACE
    )
    status: Mapped[RFPStatus] = mapped_column(
        ORMEnum(RFPStatus),nullable=False,default=RFPStatus.PENDING
    )
    outcome: Mapped[RFPOutcome] = mapped_column(
        ORMEnum(RFPOutcome),nullable=False,default=RFPOutcome.EMPTY
    )
    items_to_review: Mapped[int] = mapped_column(Integer,default=0)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
        server_default=func.now(),
    )
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
        default=func.now(),
        onupdate=func.now(),
    )
    is_active: Mapped[bool] = mapped_column(
        Boolean,
        nullable=False,
        default=True,
    )
