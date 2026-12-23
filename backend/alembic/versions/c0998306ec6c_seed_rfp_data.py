"""seed RFP data

Revision ID: c0998306ec6c
Revises: bf1a2bf99141
Create Date: 2026-12-23 14:50:55.301184

"""
from datetime import datetime, timezone
from typing import Sequence, Union
from uuid import NAMESPACE_URL, UUID, uuid5

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'c0998306ec6c'
down_revision: Union[str, Sequence[str], None] = 'bf1a2bf99141'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


RFP_SEEDS = (
    {
        "key": "rfp-1",
        "code": "T-1052",
        "title": "Summit Health — Patient Engagement Campaign",
        "client_name": "Summit Health",
        "industry": "Healthcare",
        "stage": "BRIEF",
        "status": "PENDING",
        "outcome": "EMPTY",
        "items_to_review": 0,
    },
    {
        "key": "rfp-2",
        "code": "T-1051",
        "title": "Northwind Health — Care Navigation App",
        "client_name": "Northwind Health",
        "industry": "Healthcare",
        "stage": "WORKSPACE",
        "status": "PENDING",
        "outcome": "EMPTY",
        "items_to_review": 1,
    },
    {
        "key": "rfp-3",
        "code": "T-1050",
        "title": "Riverside Medical — Brand Refresh",
        "client_name": "Riverside Medical",
        "industry": "Healthcare",
        "stage": "WORKSPACE",
        "status": "PENDING",
        "outcome": "EMPTY",
        "items_to_review": 0,
    },
    {
        "key": "rfp-4",
        "code": "T-1049",
        "title": "Cedar Wellness — Patient Engagement RFP",
        "client_name": "Cedar Wellness",
        "industry": "Healthcare",
        "stage": "WORKSPACE",
        "status": "PENDING",
        "outcome": "EMPTY",
        "items_to_review": 1,
    },
    {
        "key": "rfp-5",
        "code": "T-1048",
        "title": "Brookfield Pediatrics — Patient Acquisition",
        "client_name": "Brookfield Pediatrics",
        "industry": "Healthcare",
        "stage": "WORKSPACE",
        "status": "PENDING",
        "outcome": "EMPTY",
        "items_to_review": 1,
    },
    {
        "key": "rfp-6",
        "code": "T-1046",
        "title": "Granite Bank — Mobile Onboarding",
        "client_name": "Granite Bank",
        "industry": "Finance",
        "stage": "WORKSPACE",
        "status": "PENDING",
        "outcome": "EMPTY",
        "items_to_review": 0,
    },
    {
        "key": "rfp-7",
        "code": "T-1045",
        "title": "Meadowbrook Clinics — Member Portal",
        "client_name": "Meadowbrook Clinics",
        "industry": "Healthcare",
        "stage": "WORKSPACE",
        "status": "PENDING",
        "outcome": "EMPTY",
        "items_to_review": 0,
    },
    {
        "key": "rfp-8",
        "code": "T-1040",
        "title": "Meridian Clinics — Brand Refresh",
        "client_name": "Meridian Clinics",
        "industry": "Healthcare",
        "stage": "CLOSED",
        "status": "DONE",
        "outcome": "LOST",
        "items_to_review": 0,
    },
    {
        "key": "rfp-9",
        "code": "T-1031",
        "title": "Harborview Health — Member Portal Relaunch",
        "client_name": "Harborview Health",
        "industry": "Healthcare",
        "stage": "CLOSED",
        "status": "DONE",
        "outcome": "WON",
        "items_to_review": 0,
    },
    {
        "key": "rfp-10",
        "code": "T-1028",
        "title": "Lakeside Pediatrics — Family Portal",
        "client_name": "Lakeside Pediatrics",
        "industry": "Healthcare",
        "stage": "CLOSED",
        "status": "DONE",
        "outcome": "WON",
        "items_to_review": 0,
    },
    {
        "key": "rfp-11",
        "code": "T-1025",
        "title": "Veritas Dental — Brand System",
        "client_name": "Veritas Dental",
        "industry": "Healthcare",
        "stage": "CLOSED",
        "status": "DONE",
        "outcome": "LOST",
        "items_to_review": 0,
    },
    {
        "key": "rfp-12",
        "code": "T-1019",
        "title": "Orchard Health — Telehealth Launch",
        "client_name": "Orchard Health",
        "industry": "Healthcare",
        "stage": "CLOSED",
        "status": "DONE",
        "outcome": "WON",
        "items_to_review": 0,
    },
    {
        "key": "rfp-13",
        "code": "T-1014",
        "title": "BlueCross Mid-Atlantic — Member Comms",
        "client_name": "BlueCross Mid-Atlantic",
        "industry": "Payer",
        "stage": "CLOSED",
        "status": "DONE",
        "outcome": "WON",
        "items_to_review": 1,
    },
    {
        "key": "rfp-14",
        "code": "T-1009",
        "title": "Pinecrest Pharmacy — Loyalty Program",
        "client_name": "Pinecrest Pharmacy",
        "industry": "Retail health",
        "stage": "CLOSED",
        "status": "DONE",
        "outcome": "LOST",
        "items_to_review": 0,
    },
)

_RFPS = sa.table(
    "rfps",
    sa.column("id", sa.Uuid()),
    sa.column("code", sa.String(length=30)),
    sa.column("title", sa.String(length=254)),
    sa.column("client_name", sa.String(length=60)),
    sa.column("industry", sa.String(length=30)),
    sa.column("stage", sa.Enum("BRIEF", "WORKSPACE", "CLOSED", name="rfpstage")),
    sa.column("status", sa.Enum("PENDING", "DONE", name="rfpstatus")),
    sa.column("outcome", sa.Enum("WON", "LOST", "EMPTY", name="rfpoutcome")),
    sa.column("items_to_review", sa.Integer()),
    sa.column("created_at", sa.DateTime(timezone=True)),
    sa.column("updated_at", sa.DateTime(timezone=True)),
    sa.column("is_active", sa.Boolean()),
)


def _seed_id(key: str) -> UUID:
    return uuid5(NAMESPACE_URL, f"looprpf/rfps/{key}")


def upgrade() -> None:
    seeded_at = datetime.now(timezone.utc)
    op.bulk_insert(
        _RFPS,
        [
            {
                "id": _seed_id(seed["key"]),
                "code": seed["code"],
                "title": seed["title"],
                "client_name": seed["client_name"],
                "industry": seed["industry"],
                "stage": seed["stage"],
                "status": seed["status"],
                "outcome": seed["outcome"],
                "items_to_review": seed["items_to_review"],
                "created_at": seeded_at,
                "updated_at": seeded_at,
                "is_active": True,
            }
            for seed in RFP_SEEDS
        ],
    )


def downgrade() -> None:
    op.execute(
        _RFPS.delete().where(
            _RFPS.c.id.in_([_seed_id(seed["key"]) for seed in RFP_SEEDS])
        )
    )
