from PyQt5.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout,
    QLineEdit, QPushButton, QComboBox,
    QLabel, QListWidget, QTextEdit
)
from PyQt5.QtCore import Qt
from database.db import guardar_pregunta

class VistaPreguntas(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Gestión de Preguntas")

        main_layout = QHBoxLayout()

        # 🔹 PANEL IZQUIERDO (formulario)
        form_container = QWidget()
        form_container.setObjectName("container")
        form_container.setFixedWidth(400)

        form_layout = QVBoxLayout()

        titulo = QLabel("Crear Pregunta")

        self.input_pregunta = QTextEdit()
        self.input_pregunta.setPlaceholderText("Escribe la pregunta...")

        self.tipo = QComboBox()
        self.tipo.addItems(["Texto", "Opción múltiple"])

        self.input_opciones = QLineEdit()
        self.input_opciones.setPlaceholderText("Opciones separadas por coma")

        btn_guardar = QPushButton("Guardar pregunta")
        btn_guardar.clicked.connect(self.guardar_pregunta)

        form_layout.addWidget(titulo)
        form_layout.addWidget(self.input_pregunta)
        form_layout.addWidget(QLabel("Tipo de respuesta:"))
        form_layout.addWidget(self.tipo)
        form_layout.addWidget(self.input_opciones)
        form_layout.addWidget(btn_guardar)

        form_container.setLayout(form_layout)

        # 🔹 PANEL DERECHO (lista)
        lista_container = QWidget()
        lista_container.setObjectName("container")

        lista_layout = QVBoxLayout()

        lista_titulo = QLabel("Preguntas creadas")

        self.lista_preguntas = QListWidget()

        lista_layout.addWidget(lista_titulo)
        lista_layout.addWidget(self.lista_preguntas)

        lista_container.setLayout(lista_layout)

        # 🔹 AGREGAR A PANTALLA
        main_layout.addWidget(form_container)
        main_layout.addWidget(lista_container)

        self.setLayout(main_layout)

    def guardar_pregunta(self):
        texto = self.input_pregunta.toPlainText()
        tipo = self.tipo.currentText()
        opciones = self.input_opciones.text()

        if not texto:
            return

        guardar_pregunta(texto, tipo, opciones)

        # Mostrar en lista
        item = f"{texto} ({tipo})"
        self.lista_preguntas.addItem(item)

        # Limpiar
        self.input_pregunta.clear()
        self.input_opciones.clear()