from PyQt5.QtWidgets import (
    QWidget, QVBoxLayout, QFormLayout,
    QLineEdit, QPushButton, QComboBox
)
from PyQt5.QtCore import Qt
from ui.responder import ResponderPreguntas


class Formulario(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Formulario de Producción")

        # Layout principal (centra todo)
        main_layout = QVBoxLayout()
        main_layout.setAlignment(Qt.AlignCenter)

        # Contenedor tipo tarjeta
        container = QWidget()
        container.setObjectName("container")
        container.setFixedWidth(500)

        # Formulario
        form_layout = QFormLayout()
        form_layout.setSpacing(15)

        self.fecha = QLineEdit("20-03-2026")
        self.maquina = QLineEdit()
        self.usuario = QLineEdit()
        self.area = QLineEdit()

        self.turno = QComboBox()
        self.turno.addItems(["Mañana", "Tarde", "Noche"])

        form_layout.addRow("Fecha:", self.fecha)
        form_layout.addRow("Máquina:", self.maquina)
        form_layout.addRow("Usuario:", self.usuario)
        form_layout.addRow("Área:", self.area)
        form_layout.addRow("Turno:", self.turno)

        #Botón (esto faltaba)
        btn = QPushButton("Continuar")
        btn.clicked.connect(self.ir_a_preguntas)

        #Layout interno
        layout_container = QVBoxLayout()
        layout_container.addLayout(form_layout)
        layout_container.addWidget(btn)

        container.setLayout(layout_container)

        #Agregar al layout principal
        main_layout.addWidget(container)

        self.setLayout(main_layout)

    #Navegación a preguntas
    def ir_a_preguntas(self):
        self.ventana = ResponderPreguntas()
        self.ventana.showMaximized()
        self.close()