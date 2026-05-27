"""Migración inicial TechBol

Revision ID: 8dc6e7fbcfc0
Revises: 
Create Date: 2026-05-26 19:54:01.220479

"""
from alembic import op 
import sqlalchemy as sa 



revision ='8dc6e7fbcfc0'
down_revision =None 
branch_labels =None 
depends_on =None 


def upgrade ():

    op .create_table ('cliente',
    sa .Column ('id',sa .Integer (),nullable =False ),
    sa .Column ('nombre',sa .String (length =100 ),nullable =False ),
    sa .Column ('telefono',sa .String (length =20 ),nullable =True ),
    sa .PrimaryKeyConstraint ('id')
    )
    op .create_table ('producto',
    sa .Column ('id',sa .Integer (),nullable =False ),
    sa .Column ('nombre',sa .String (length =100 ),nullable =False ),
    sa .Column ('precio',sa .Float (),nullable =False ),
    sa .Column ('stock',sa .Integer (),nullable =False ),
    sa .PrimaryKeyConstraint ('id')
    )
    op .create_table ('pedido',
    sa .Column ('id',sa .Integer (),nullable =False ),
    sa .Column ('fecha',sa .DateTime (),nullable =True ),
    sa .Column ('monto',sa .Float (),nullable =False ),
    sa .Column ('producto_id',sa .Integer (),nullable =False ),
    sa .Column ('cliente_id',sa .Integer (),nullable =False ),
    sa .ForeignKeyConstraint (['cliente_id'],['cliente.id'],),
    sa .ForeignKeyConstraint (['producto_id'],['producto.id'],),
    sa .PrimaryKeyConstraint ('id')
    )



def downgrade ():

    op .drop_table ('pedido')
    op .drop_table ('producto')
    op .drop_table ('cliente')

