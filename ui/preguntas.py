from PyQt5.QtWidgets import QWidget, QVBoxLayout, QLabel, QComboBox, QPushButton
from services.preguntas_service import obtener_preguntas


class Preguntas(QWidget):
    def __init__(self):
        super().__init__()

        self.layout = QVBoxLayout()
        self.setLayout(self.layout)

        self.inputs = []

    def cargar_preguntas(self):
        # limpiar layout
        for i in reversed(range(self.layout.count())):
            self.layout.itemAt(i).widget().deleteLater()

        preguntas = obtener_preguntas()

        for p in preguntas:
            label = QLabel(p["texto"])
            combo = QComboBox()
            combo.addItems(["Sí", "No"])

            self.layout.addWidget(label)
            self.layout.addWidget(combo)

            self.inputs.append((p["id"], combo))

        btn = QPushButton("Finalizar")
        self.layout.addWidget(btn)