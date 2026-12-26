"""poll option label in Kazakh

Revision ID: b7d2f4a9c1e3
Revises: a1f3c5e7d902
Create Date: 2026-12-26 12:00:00.000000
"""
import sqlalchemy as sa
from alembic import op

revision = "b7d2f4a9c1e3"
down_revision = "a1f3c5e7d902"
branch_labels = None
depends_on = None

LABELS = {"yes": "🟢 Келемін", "no": "🔴 Келе алмаймын", "maybe": "🟡 Әзірге ойланып жүрмін"}


def upgrade() -> None:
    op.add_column("poll_options", sa.Column("label_kk", sa.String(length=100), nullable=True))
    # Уже созданные опросы явки тоже получают казахские подписи кнопок.
    for code, label in LABELS.items():
        op.execute(
            sa.text(
                "UPDATE poll_options SET label_kk = :label WHERE code = :code "
                "AND poll_id IN (SELECT id FROM polls WHERE kind = 'attendance')"
            ).bindparams(label=label, code=code)
        )


def downgrade() -> None:
    op.drop_column("poll_options", "label_kk")
