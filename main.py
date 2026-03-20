import sys
from PyQt5.QtWidgets import QApplication, QStackedWidget

from ui.login import Login
from ui.formulario import Formulario
from ui.preguntas import Preguntas
from ui.admin_preguntas import AdminPreguntas


if __name__ == "__main__":
    app = QApplication(sys.argv)

    stack = QStackedWidget()

    login = Login(on_login=None)
    formulario = Formulario()
    preguntas = Preguntas()
    admin = AdminPreguntas()

    # 🔗 lógica de roles
    def manejar_login(rol):
        if rol == "admin":
            stack.setCurrentWidget(admin)
        else:
            stack.setCurrentWidget(formulario)

    login.on_login = manejar_login

    # ➕ agregar vistas
    stack.addWidget(login)
    stack.addWidget(formulario)
    stack.addWidget(preguntas)
    stack.addWidget(admin)

    # 👈 ESTA LÍNEA ES LA CLAVE
    stack.setCurrentWidget(login)

    stack.show()

    # 🔗 formulario → preguntas
    formulario.btn_continuar.clicked.connect(
        lambda: [preguntas.cargar_preguntas(), stack.setCurrentWidget(preguntas)]
    )

    sys.exit(app.exec_())