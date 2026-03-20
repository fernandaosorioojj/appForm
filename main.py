import sys
import os
from PyQt5.QtWidgets import QApplication
from ui.login import Login
from database.db import crear_tablas, insertar_usuarios_iniciales

app = QApplication(sys.argv)

# 🔥 Inicializar base de datos
crear_tablas()
insertar_usuarios_iniciales()

# 🎨 Cargar estilos (seguro)
ruta_estilo = os.path.join(os.path.dirname(__file__), "assets", "styles.qss")

if os.path.exists(ruta_estilo):
    with open(ruta_estilo, "r") as f:
        app.setStyleSheet(f.read())
else:
    print("No se encontró styles.qss")

# 🔐 SIEMPRE EMPIEZA CON LOGIN
window = Login()
window.showMaximized()

# Ejecutar app
sys.exit(app.exec_())