from PyQt5.QtWidgets import (
    QWidget, QVBoxLayout, QLabel,
    QLineEdit, QPushButton, QComboBox
)
from PyQt5.QtCore import Qt
from database.db import obtener_preguntas


class ResponderPreguntas(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Responder Preguntas")

        layout = QVBoxLayout()
        layout.setAlignment(Qt.AlignCenter)

        container = QWidget()
        container.setObjectName("container")
        container.setFixedWidth(500)

        form_layout = QVBoxLayout()

        #CARGAR DESDE BASE DE DATOS
        preguntas_db = obtener_preguntas()

        self.respuestas = []

        # Si no hay preguntas
        if not preguntas_db:
            form_layout.addWidget(QLabel("No hay preguntas disponibles"))
        else:
            for texto, tipo, opciones in preguntas_db:
                label = QLabel(texto)
                form_layout.addWidget(label)

                if tipo == "Texto":
                    input_respuesta = QLineEdit()
                    form_layout.addWidget(input_respuesta)
                    self.respuestas.append(input_respuesta)

                elif tipo == "Opción múltiple":
                    combo = QComboBox()
                    lista_opciones = opciones.split(",") if opciones else []
                    combo.addItems([op.strip() for op in lista_opciones])

                    form_layout.addWidget(combo)
                    self.respuestas.append(combo)

        # Botón enviar
        btn = QPushButton("Enviar respuestas")
        btn.clicked.connect(self.enviar_respuestas)

        form_layout.addWidget(btn)

        container.setLayout(form_layout)
        layout.addWidget(container)

        self.setLayout(layout)

    # (por ahora solo imprime)
    def enviar_respuestas(self):
        resultados = []

        for r in self.respuestas:
            if isinstance(r, QLineEdit):
                resultados.append(r.text())
            elif isinstance(r, QComboBox):
                resultados.append(r.currentText())

        print("Respuestas:", resultados)