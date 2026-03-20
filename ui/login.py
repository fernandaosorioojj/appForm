from PyQt5.QtWidgets import QWidget, QVBoxLayout, QLineEdit, QPushButton, QLabel, QMessageBox
from services.user_service import obtener_usuario


class Login(QWidget):
    def __init__(self, on_login):
        super().__init__()
        self.on_login = on_login

        layout = QVBoxLayout()

        layout.addWidget(QLabel("Usuario"))
        self.user = QLineEdit()

        layout.addWidget(QLabel("Contraseña"))
        self.password = QLineEdit()
        self.password.setEchoMode(QLineEdit.Password)

        btn = QPushButton("Ingresar")
        btn.clicked.connect(self.login)

        layout.addWidget(self.user)
        layout.addWidget(self.password)
        layout.addWidget(btn)

        self.setLayout(layout)

    def login(self):
        user = self.user.text()
        pwd = self.password.text()

        resultado = obtener_usuario(user, pwd)

        if resultado:
            self.on_login(resultado["rol"])
        else:
            QMessageBox.warning(self, "Error", "Credenciales incorrectas")