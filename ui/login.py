from PyQt5.QtWidgets import (
    QWidget, QVBoxLayout, QLineEdit,
    QPushButton, QLabel, QMessageBox
)
from PyQt5.QtCore import Qt

from ui.formulario import Formulario
from ui.preguntas import VistaPreguntas


class Login(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Login")

        main_layout = QVBoxLayout()
        main_layout.setAlignment(Qt.AlignCenter)

        container = QWidget()
        container.setObjectName("container")
        container.setFixedWidth(300)

        layout = QVBoxLayout()

        titulo = QLabel("Iniciar Sesión")
        titulo.setAlignment(Qt.AlignCenter)

        self.usuario = QLineEdit()
        self.usuario.setPlaceholderText("Usuario")

        self.password = QLineEdit()
        self.password.setPlaceholderText("Contraseña")
        self.password.setEchoMode(QLineEdit.Password)

        btn_login = QPushButton("Ingresar")
        btn_login.clicked.connect(self.validar_login)

        layout.addWidget(titulo)
        layout.addWidget(self.usuario)
        layout.addWidget(self.password)
        layout.addWidget(btn_login)

        container.setLayout(layout)

        main_layout.addWidget(container)
        self.setLayout(main_layout)

    def validar_login(self):
        user = self.usuario.text()
        pwd = self.password.text()

        #SIMULACIÓN (luego lo conectamos a DB)
        if user == "admin" and pwd == "123":
            self.abrir_gestion()
        elif user == "operario" and pwd == "123":
            self.abrir_formulario()
        else:
            QMessageBox.warning(self, "Error", "Credenciales incorrectas")

    def abrir_gestion(self):
        self.ventana = VistaPreguntas()
        self.ventana.showMaximized()
        self.close()

    def abrir_formulario(self):
        self.ventana = Formulario()
        self.ventana.showMaximized()
        self.close()