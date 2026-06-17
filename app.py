from flask import Flask, render_template, request, redirect, url_for, session

app = Flask(__name__)
# Clave secreta necesaria para mantener las sesiones del administrador seguras
app.secret_key = 'clave_secreta_cas_jordan_2026'

# ===== BASE DE DATOS EN MEMORIA (Listas de Python) =====
# Contiene productos iniciales para que la página nunca aparezca vacía
productos = [
    {
        "id": 0,
        "nombre": "MacBook Pro M3",
        "categoria": "Laptops",
        "categoria_key": "laptops",
        "descripcion": "Chip M3, 16GB RAM, 512GB SSD. Pantalla Liquid Retina XDR de 14 pulgadas.",
        "precio": "S/. 7,499",
        "precio_num": 7499,
        "imagen": "https://images.unsplash.com/photo-1517336714731-489689fd1ca8?w=600&q=80",
        "badge": "Top Ventas"
    },
    {
        "id": 1,
        "nombre": "iPhone 15 Pro Max",
        "categoria": "Celulares",
        "categoria_key": "celulares",
        "descripcion": "Diseño de titanio, chip A17 Pro, sistema de cámaras potente. 256GB.",
        "precio": "S/. 4,899",
        "precio_num": 4899,
        "imagen": "https://images.unsplash.com/photo-1510557880182-3d4d3cba35a5?w=600&q=80",
        "badge": "10% DCTO"
    },
    {
        "id": 2,
        "nombre": "Audífonos Sony WH-1000XM5",
        "categoria": "Accesorios",
        "categoria_key": "accesorios",
        "descripcion": "Cancelación de ruido líder en la industria, llamadas ultra nítidas.",
        "precio": "S/. 1,299",
        "precio_num": 1299,
        "imagen": "https://images.unsplash.com/photo-1505740420928-5e560c06d30e?w=600&q=80",
        "badge": "Nuevo"
    }
]

servicios = [
    {
        "icono": "fas fa-laptop",
        "nombre": "Mantenimiento de Laptops",
        "descripcion": "Limpieza interna profunda, cambio de pasta térmica y optimización de sistema operativo."
    },
    {
        "icono": "fas fa-virus-slash",
        "nombre": "Eliminación de Virus y Malware",
        "descripcion": "Análisis profundo de seguridad, desinfección y respaldo de archivos del cliente."
    },
    {
        "icono": "fas fa-database",
        "nombre": "Recuperación de Datos",
        "descripcion": "Extracción y rescate de información crucial desde discos duros, SSDs o USBs dañados."
    }
]

# ===== RUTA PRINCIPAL (PÁGINA DE CLIENTES) =====
@app.route('/')
def index():
    # Simulamos los destacados tomando los 3 primeros productos de la lista
    destacados = productos[:3]
    return render_template('index.html', productos=productos, destacados=destacados, servicios=servicios)

# ===== RUTA DE LOGIN (INICIO DE SESIÓN) =====
@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        usuario = request.form.get('usuario')
        contrasena = request.form.get('contrasena')
        
        # Credenciales solicitadas para el acceso administrativo
        if usuario == 'Jairo' and contrasena == '1234':
            session['admin_logeado'] = True
            return redirect(url_for('admin'))
        else:
            return render_template('login.html', error="Credenciales incorrectas. Inténtalo de nuevo.")
            
    return render_template('login.html')

# ===== RUTA DEL PANEL DE ADMINISTRACIÓN (DASHBOARD + CRUD) =====
@app.route('/admin')
def admin():
    # Validar que nadie entre a la fuerza sin logearse
    if not session.get('admin_logeado'):
        return redirect(url_for('login'))
        
    # Datos estáticos calculados para cumplir los requerimientos visuales del Dashboard
    total_ventas = "S/. 15,240"
    visitas_mes = "1,840"
    stock_total = len(productos)
    
    return render_template('admin.html', 
                           productos=productos, 
                           total_ventas=total_ventas, 
                           visitas_mes=visitas_mes, 
                           stock_total=stock_total)

# ===== ACCIÓN CRUD: AGREGAR PRODUCTO =====
@app.route('/admin/agregar', methods=['POST'])
def agregar_producto():
    if not session.get('admin_logeado'):
        return redirect(url_for('login'))
        
    nombre = request.form.get('nombre')
    categoria = request.form.get('categoria')
    descripcion = request.form.get('descripcion')
    precio_input = request.form.get('precio')
    imagen = request.form.get('imagen')
    
    try:
        precio_num = int(precio_input)
    except (ValueError, TypeError):
        precio_num = 0

    # Generar un ID numérico simple basado en el elemento más alto o el largo
    nuevo_id = productos[-1]['id'] + 1 if productos else 0
    
    nuevo_prod = {
        "id": nuevo_id,
        "nombre": nombre,
        "categoria": categoria,
        "categoria_key": "laptops" if categoria == "Laptops" else ("celulares" if categoria == "Celulares" else "accesorios"),
        "descripcion": descripcion,
        "precio": f"S/. {precio_num:,}",
        "precio_num": precio_num,
        # Si no pone imagen, le asignamos una por defecto de tecnología para que no se rompa el diseño
        "imagen": imagen if imagen else "https://images.unsplash.com/photo-1531297484001-80022131f5a1?w=600&q=80",
        "badge": "Nuevo"
    }
    
    productos.append(nuevo_prod)
    return redirect(url_for('admin'))

# ===== ACCIÓN CRUD: ELIMINAR PRODUCTO =====
@app.route('/admin/eliminar/<int:prod_id>')
def eliminar_producto(prod_id):
    if not session.get('admin_logeado'):
        return redirect(url_for('login'))
        
    global productos
    # Filtramos la lista removiendo el ID seleccionado
    productos = [p for p in productos if p['id'] != prod_id]
    return redirect(url_for('admin'))

# ===== CERRAR SESIÓN =====
@app.route('/logout')
def logout():
    session.pop('admin_logeado', None)
    return redirect(url_for('index'))

if __name__ == '__main__':
    # Ejecución local en modo debug
    app.run(debug=True)