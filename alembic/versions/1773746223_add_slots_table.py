"""
Add slots table

Revision ID: 1773746223
Revises: 0
Create Date: Y-03-17 11:17:03.%fZ
"""
from alembic import op
import sqlalchemy as sa

revision = '1773746223'
down_revision = None
branch_labels = None
depends_on = None

def upgrade():
    op.create_table(
        'slots',
        sa.Column('id', sa.Integer(), nullable=False, primary_key=True),
        sa.Column('office_id', sa.Integer(), nullable=False),
        sa.Column('date', sa.Date(), nullable=False),
        sa.Column('start_time', sa.Time(), nullable=False),
        sa.Column('end_time', sa.Time(), nullable=False),
        sa.Column('booked', sa.Boolean(), server_default='false', nullable=False),
        sa.Column('booked_by', sa.Integer(), sa.ForeignKey('users.id'), nullable=True),
        sa.CheckConstraint('start_time < end_time', name='slot_overlap'),
    )

def downgrade():
    op.drop_table('slots')
