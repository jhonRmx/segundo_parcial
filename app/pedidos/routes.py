from flask import Blueprint ,render_template ,request ,redirect ,url_for 
from app import db 
from app .models import Pedido ,Cliente ,Producto 

bp_pedidos =Blueprint ('bp_pedidos',__name__ )

@bp_pedidos .route ('/')
def index ():
    pedidos =Pedido .query .all ()
    clientes =Cliente .query .all ()
    productos =Producto .query .all ()
    return render_template ('pedidos/index.html',pedidos =pedidos ,clientes =clientes ,productos =productos )

@bp_pedidos .route ('/crear',methods =['POST'])
def crear ():
    monto =float (request .form .get ('monto'))
    producto_id =int (request .form .get ('producto_id'))
    cliente_id =int (request .form .get ('cliente_id'))

    nuevo_pedido =Pedido (monto =monto ,producto_id =producto_id ,cliente_id =cliente_id )
    db .session .add (nuevo_pedido )
    db .session .commit ()

    return redirect (url_for ('bp_pedidos.index'))





@bp_pedidos .route ('/update/<int:id>',methods =['GET','POST'])
def update (id ):
    pedido =Pedido .query .get_or_404 (id )

    if request .method =='POST':
        pedido .monto =float (request .form .get ('monto'))
        pedido .producto_id =int (request .form .get ('producto_id'))
        pedido .cliente_id =int (request .form .get ('cliente_id'))
        db .session .commit ()
        return redirect (url_for ('bp_pedidos.index'))


    clientes =Cliente .query .all ()
    productos =Producto .query .all ()
    return render_template ('pedidos/update.html',pedido =pedido ,clientes =clientes ,productos =productos )

@bp_pedidos .route ('/delete/<int:id>')
def delete (id ):
    pedido =Pedido .query .get_or_404 (id )
    db .session .delete (pedido )
    db .session .commit ()
    return redirect (url_for ('bp_pedidos.index'))