from flask import Flask, jsonify,render_template
from flask_mysqldb import MySQL

app= Flask(__name__)

mysql = MySQL(app) #crear la instacia mysql 

# conexion a la BD tienda_db en mysql
app.config['MYSQL_HOST'] = 'localhost'
app.config['MYSQL_USER'] = 'root'
app.config['MYSQL_PASSWORD'] = ""
app.config['MYSQL_DB'] = 'tienda_db'


# probar testear la conexion a la BD
@app.route('/testdb')
def testdb():
    cursor = mysql.connection.cursor() #con este cursor se puede ejecutar consultas SQL y abrimos un canal de comunicacion con la BD
    sql="SElECT 1" #consulta SQL para probar la conexion a la BD
    cursor.execute(sql) #ejecutamos la consulta SQL
    return 'Conexion a la BD exitosa... !!!' 





@app.route('/')
def index():
    #return 'Hola Mundo'
    return render_template('index.html')




#IMPLEMENTAR ENPOINTS GET /CATEGORIA ->tds categorias
@app.route('/categoria',methods=['GET'])#acceder ruta metodo get 
def listar_categorias():
    cursor = mysql.connection.cursor() #con este cursor se puede ejecutar consultas SQL y abrimos un canal de comunicacion con la BD
    sql="SELECT id ,nombre FROM categoria" #consulta SQL para obtener toda la tabla de  categoria id,nombre
    cursor.execute(sql) #ejecutamos la consulta SQL

    datos = cursor.fetchall() #obtenemos los resultados de la consulta SQL fetchall->recuperar tds los resultados de la consulta SQL y almacenarlos en la variable datos
    
    if datos is None: 
        msg={
            'mensaje':'No se encontraron categorias'
        }
        return jsonify(msg) 
    
    #guardando en forma de diccionario formato json 
    categorias = [] #lista vacia para almacenar las categorias
    for fila in datos: #recorrer cada fila de los datos obtenidos de la consulta
        categorias.append(
            {
                'id':fila[0],
                'nombre':fila[1]
            }
        ) #agregar un diccionario con id y nombre a la lista categorias
    cursor.close() #cerrar el cursor para liberar recursos
    return jsonify(categorias) #devolvemos los resultados en formato JSON

@app.route('/productos',methods=['GET'])#acceder ruta metodo get 
def listar_productos():
    cursor = mysql.connection.cursor() #con este cursor se puede ejecutar consultas SQL y abrimos un canal de comunicacion con la BD
    sql="SELECT id ,nombre,precio,stock,categoria_id FROM producto" #consulta SQL para obtener toda la tabla de  categoria id,nombre
    cursor.execute(sql) #ejecutamos la consulta SQL

    datos = cursor.fetchall() #obtenemos los resultados de la consulta SQL fetchall->recuperar tds los resultados de la consulta SQL y almacenarlos en la variable datos
    
    if datos is None: 
        msg={
            'mensaje':'No se encontraron categorias'
        }
        return jsonify(msg) 
    
    #guardando en forma de diccionario formato json 
    categorias = [] #lista vacia para almacenar las categorias
    for fila in datos: #recorrer cada fila de los datos obtenidos de la consulta
        categorias.append(
            {
                "id":fila[0],
                "nombre":fila[1],
                "precio":float(fila[2]),
                "stock":fila[3],
                "categoria_id":fila[4]
            }
        ) #agregar un diccionario con id y nombre a la lista categorias
    cursor.close() #cerrar el cursor para liberar recursos
    return jsonify(categorias) 
#enpoint GET /PRODUCTO -> tds los productos ---------------------------------------------------------------

# vamos obtener un producto con id como parametro de la ruta
@app.route('/productos/<int:id>',methods=['GET'])#acceder ruta metodo get
def producto_id(id):
    cursor = mysql.connection.cursor() #con este cursor se puede ejecutar consultas SQL y abrimos un canal de comunicacion con la BD
    sql="""SELECT id ,nombre,precio,stock,categoria_id FROM producto WHERE id= %s""" #consulta SQL para obtener un producto por id
    cursor.execute(sql,(id,)) #ejecutamos la consulta SQL pasando el id como parametro
    datos = cursor.fetchone() #obtenemos el resultado de la consulta SQL fetchone->recuperar un solo resultado de la consulta SQL y almacenarlo en la variable datos

    if datos == null: #si no se encuentra el producto con el id especificado
        msg={
            'mensaje':'Producto no encontrado'
        }
        return jsonify(msg) #devolvemos un mensaje de error en formato JSON
    
    productos=[]
    productos.append(
        {
            "id":datos[0],
            "nombre":datos[1],
            "precio":float(datos[2]),
            "stock":datos[3],
            "categoria_id":datos[4]
        }
    )  


    #ejercicio get categorias con id como parametro de la ruta :  GET  /categorias/<id> ----------------------------------------------------------------
    @app.route('/categoria/<int:id>',methods=['GET'])#acceder ruta metodo get
    def categoria_id(id):
        cursor = mysql.connection.cursor() #con este cursor se puede ejecutar consultas SQL y abrimos un canal de comunicacion con la BD
        sql="""SELECT id ,nombre FROM categoria WHERE id= %s""" #consulta SQL para obtener una categoria por id
        cursor.execute(sql,(id,)) #ejecutamos la consulta SQL pasando el id como parametro
        datos = cursor.fetchone() #obtenemos el resultado de la consulta SQL fetchone->recuperar un solo resultado de la consulta SQL y almacenarlo en la variable datos

        if datos is None: #si no se encuentra la categoria con el id especificado
            msg={
                'mensaje':'Categoria no encontrada'
            }
            return jsonify(msg) #devolvemos un mensaje de error en formato JSON
        
        categoria=[]
        categoria.append(
            {
                "id":datos[0],
                "nombre":datos[1]
            }
        )
        cursor.close() # Es buena práctica cerrar el canal
        return jsonify(categoria)
       


    #POST 
@app.route('/productos_categoria',methods=['GET'])
def productos_con_categoria():
    cursor =mysql.connection.cursor()
    sql="""select p.id, p.nombre, p.precio, p.stock, c.nombre
        from producto p 
        join categoria c on c.id =p.categoria_id"""
    cursor.execute(sql)
    datos =cursor.fetchall()

    productos=[]

    for fila in datos:
        productos.append(
        {
            "id":fila[0],
            "nombre":fila[1],
            "precio":float(fila[2]),
            "stock":fila[3],
            "categoria":fila[4]
        }
        )  
    cursor.close()
    return jsonify(productos)


@app.route('/productos/categoria/<int:id>',methods=['GET'])
def productos_por_categoria (id):
    cursor = mysql.connection.cursor()
    sql="""select p.id, p.nombre, p.precio, p.stock , c.nombre
            from producto p
            join categoria c on c.id =p.categoria_id
            where c.id = %s"""
    cursor.execute(sql,(id,))
    datos =cursor.fetchall()

    productos=[]

    for fila in datos:
        productos.append(
        {
            "id":fila[0],
            "nombre":fila[1],
            "precio":float(fila[2]),
            "stock":fila[3],
            "categoria_id":fila[4]
        }
        )  
    cursor.close()
    return jsonify(productos)

#producto mas caro
@app.route('/productos/mayor',methods=['GET'])
def productosmayor():
    cursor = mysql.connection.cursor()
    sql="""select id, nombre, precio,stock , nombre
            from producto ORDER BY precio DESC LIMIT 1"""
    cursor.execute(sql)
    datos =cursor.fetchall()

    productos=[]

    for fila in datos:
        productos.append(
        {
            "id":fila[0],
            "nombre":fila[1],
            "precio":float(fila[2]),
            "stock":fila[3],
            "categoria_id":fila[4]
        }
        )  
    cursor.close()
    return jsonify(productos)

#poco STock
@app.route('/productos/menor',methods=['GET'])
def productosmenor():
    cursor = mysql.connection.cursor()
    sql="""select id, nombre, precio,stock , nombre
            from producto ORDER BY stock ASC LIMIT 1"""
    cursor.execute(sql)
    datos =cursor.fetchall()

    productos=[]

    for fila in datos:
        productos.append(
        {
            "id":fila[0],
            "nombre":fila[1],
            "precio":float(fila[2]),
            "stock":fila[3],
            "categoria_id":fila[4]
        }
        )  
    cursor.close()
    return jsonify(productos)

#listado de numero de productos por categoria
@app.route('/productos/porcategoria',methods=['GET'])
def productoscategoria():
    cursor = mysql.connection.cursor()
    sql="""SELECT C.nombre,SUM(P.stock) AS 'Cantidad de porductos' FROM producto P
            JOIN categoria C ON C.id=P.categoria_id
            GROUP BY C.id,C.nombre"""
    cursor.execute(sql)
    datos =cursor.fetchall()

    productos=[]

    for fila in datos:
        productos.append(
        {
            "nombre":fila[0],
            "Cantidad_de_productoa":fila[1]
        }
        )  
    cursor.close()
    return jsonify(productos)

# clonar replicar html endpoints hacer algo similar 
if __name__ =='__main__':
    app.run(debug=True)