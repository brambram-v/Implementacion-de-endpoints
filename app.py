from flask import Flask, jsonify, render_template
from flask_mysqldb import MySQL


app = Flask(__name__)

mysql = MySQL(app)

#Conexion a la base de datos tienda_db

app.config['MYSQL_HOST'] = "localhost"
app.config['MYSQL_USER'] = "root"
app.config['MYSQL_PASSWORD'] = ""
app.config['MYSQL_DB']= "tienda_db"

@app.route('/testdb')
def test():
    cursor = mysql.connection.cursor()
    sql = "SELECT 1"
    cursor.execute(sql)
    return "CONEXION EXITOSA!!!"

#Producto mas caro
@app.route('/producto-mas-caro')
def producto_mas_caro():
    cursor = mysql.connection.cursor()
    sql = """
        SELECT id, nombre, precio, stock, categoria_id
        FROM producto
        ORDER BY precio DESC
        LIMIT 1
    """
    cursor.execute(sql)
    data = cursor.fetchone()

    return jsonify(data)

#Producto con poco stock
@app.route('/producto-poco-stock')
def producto_poco_stock():
    cursor = mysql.connection.cursor()
    sql = """
        SELECT id, nombre, precio, stock, categoria_id
        FROM producto
        WHERE stock < 10
    """
    cursor.execute(sql)
    data = cursor.fetchall()

    return jsonify(data)

#Cantidad de productos por categoria
@app.route('/productos-por-categoria')
def productos_por_categoria():
    cursor = mysql.connection.cursor()
    sql = """
        SELECT c.nombre, COUNT(p.id) AS cantidad_productos
        FROM categoria c
        LEFT JOIN producto p ON c.id = p.categoria_id
        GROUP BY c.id, c.nombre
    """
    cursor.execute(sql)
    data = cursor.fetchall()

    return jsonify(data)

@app.route('/')
def inicio():
    return "<h1>Servidor flask en ejecucion</h1>"

if __name__ == "__main__":
    app.run(debug = True)