from PyQt5.QtWidgets import QWidget, QVBoxLayout, QPushButton, QListWidget


class AdminPreguntas(QWidget):
    def __init__(self):
        super().__init__()

        layout = QVBoxLayout()

        self.lista = QListWidget()
        layout.addWidget(self.lista)

        btn_agregar = QPushButton("Agregar pregunta")
        layout.addWidget(btn_agregar)

        btn_eliminar = QPushButton("Eliminar")
        layout.addWidget(btn_eliminar)

        self.setLayout(layout)