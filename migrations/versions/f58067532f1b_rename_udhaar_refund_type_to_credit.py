"""rename udhaar refund type to credit

Revision ID: f58067532f1b
Revises: f3a59b6d2302
Create Date: 2026-12-26 17:46:38.107155

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'f58067532f1b'
down_revision: Union[str, Sequence[str], None] = 'f3a59b6d2302'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.drop_constraint("ck_sale_returns_refund_type", "sale_returns", type_="check")
    op.execute("UPDATE sale_returns SET refund_type = 'credit' WHERE refund_type = 'udhaar'")
    op.create_check_constraint(
        "ck_sale_returns_refund_type", "sale_returns", "refund_type IN ('cash', 'credit')"
    )


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_constraint("ck_sale_returns_refund_type", "sale_returns", type_="check")
    op.execute("UPDATE sale_returns SET refund_type = 'udhaar' WHERE refund_type = 'credit'")
    op.create_check_constraint(
        "ck_sale_returns_refund_type", "sale_returns", "refund_type IN ('cash', 'udhaar')"
    )
