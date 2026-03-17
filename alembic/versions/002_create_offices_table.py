"""create offices table

Revision ID: 002
Revises: 001
Create Date: 2024-06-10 00:00:00.000000

"""
from alembic import op
import sqlalchemy as sa

revision = '002'
down_revision = '001'

def upgrade():
    op.create_table(
        'offices',
        sa.Column('id', sa.Integer, primary_key=True),
        sa.Column('office_name', sa.String(100), nullable=False),
        sa.Column('address', sa.String(255), nullable=False),
        sa.Column('open_time', sa.Time, nullable=False),
        sa.Column('close_time', sa.Time, nullable=False),
        sa.Column('slot_duration_minutes', sa.Integer, sa.CheckConstraint("slot_duration_minutes>0"), nullable=False),
        sa.Column('created_at', sa.DateTime(timezone=True), server_default=sa.func.now())
    )

def downgrade():
    op.drop_table('offices')
