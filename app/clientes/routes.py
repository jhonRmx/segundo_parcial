from flask import Blueprint ,render_template ,request ,redirect ,url_for 
from app import db 
from app .models import Cliente 

bp_clientes =Blueprint ('bp_clientes',__name__ )

@bp_clientes .route ('/')
def index ():
    clientes =Cliente .query .all ()
    return render_template ('clientes/index.html',clientes =clientes )

@bp_clientes .route ('/crear',methods =['POST'])
def crear ():
    nombre =request .form .get ('nombre')
    telefono =request .form .get ('telefono')

    nuevo_cliente =Cliente (nombre =nombre ,telefono =telefono )
    db .session .add (nuevo_cliente )
    db .session .commit ()

    return redirect (url_for ('bp_clientes.index'))

@bp_clientes .route ('/update/<int:id>',methods =['GET','POST'])
def update (id ):
    cliente =Cliente .query .get_or_404 (id )

    if request .method =='POST':
        cliente .nombre =request .form .get ('nombre')
        cliente .telefono =request .form .get ('telefono')
        db .session .commit ()
        return redirect (url_for ('bp_clientes.index'))

    return render_template ('clientes/update.html',cliente =cliente )

@bp_clientes .route ('/delete/<int:id>')
def delete (id ):
    cliente =Cliente .query .get_or_404 (id )
    db .session .delete (cliente )
    db .session .commit ()

    return redirect (url_for ('bp_clientes.index'))