from flask import Flask, jsonify, render_template
from flask_mysqldb import MySQL
app = Flask(__name__)



#conexion a la base de datos tiendadb en mysql
app.config['MYSQL_HOST'] = 'localhost'
app.config['MYSQL_USER'] = 'root'
app.config['MYSQL_PASSWORD'] = '123456admin'
app.config['MYSQL_DB'] = 'tienda_db'

mysql = MySQL(app)

@app.route('/')
def test():
    cursor = mysql.connection.cursor()
    sql = "SELECT 1"
    cursor.execute(sql)
    return "conexion exitosa a la base de datos"


@app.route('/producto_mas_caro', methods=['GET'])
def obtener_producto_mas_caro():
    cursor = mysql.connection.cursor()
    cursor.execute("SELECT id, nombre, precio, stock FROM producto ORDER BY precio DESC LIMIT 1")
    data = cursor.fetchall()
    productos = []
    for fila in data:
        productos.append({
            "id": fila[0],
            "nombre": fila[1],
            "precio": fila[2],
            "stock": fila[3]
        })
    cursor.close()
    return jsonify(productos)


@app.route('/producto_poco_stock', methods=['GET'])
def obtener_producto_poco_stock():
    cursor = mysql.connection.cursor()
    cursor.execute("SELECT id, nombre, precio, stock FROM producto ORDER BY stock ASC LIMIT 1")
    data = cursor.fetchall()
    productos = []
    for fila in data:
        productos.append({
            "id": fila[0],
            "nombre": fila[1],
            "precio": fila[2],
            "stock": fila[3]
        })
    cursor.close()
    return jsonify(productos)


@app.route('/cantidad_productos_por_categoria/<int:id>', methods=['GET'])
def obtener_productos_por_categoria(id):
    cursor = mysql.connection.cursor()
    cursor.execute("SELECT id, nombre, precio, stock, categoria_id FROM producto WHERE categoria_id = %s", (id,))
    data = cursor.fetchall()
    productos = []
    for fila in data:
        productos.append({
            "id": fila[0],
            "nombre": fila[1],
            "precio": fila[2],
            "stock": fila[3],
            "categoria_id": fila[4]
        })
    cursor.close()
    return jsonify(productos)


if __name__ == "__main__":
    app.run(debug=True)
