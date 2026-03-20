from PyQt5.QtWidgets import (
    QWidget, QLabel, QVBoxLayout, QLineEdit,
    QPushButton, QComboBox, QDateEdit, QMessageBox,
    QFormLayout, QApplication, QHBoxLayout, QFrame
)
from PyQt5.QtCore import Qt, QDate, QTimer


class Formulario(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Formulario Producción")

        #tamaño relativo a pantalla
        screen = QApplication.primaryScreen().availableGeometry()
        width = int(screen.width() * 0.95)
        height = int(screen.height() * 0.7)
        self.setFixedSize(width, height)

        #configuración ventana
        self.setWindowFlags(
            Qt.Window
            | Qt.CustomizeWindowHint
            | Qt.WindowTitleHint
            | Qt.WindowStaysOnTopHint
        )

        #mantener siempre al frente
        self.timer = QTimer()
        self.timer.timeout.connect(self.mantener_al_frente)
        self.timer.start(1000)

        self.init_ui()

#bloquear cierre
    def closeEvent(self, event):
        event.ignore()

    def init_ui(self):
        main_layout = QVBoxLayout()

        #header
        header = QFrame()
        header.setObjectName("header")

        header_layout = QHBoxLayout()
        title = QLabel("Formulario de Producción")
        title.setObjectName("title")

        header_layout.addWidget(title)
        header_layout.addStretch()
        header.setLayout(header_layout)

        main_layout.addWidget(header)

        #formulario
        form_layout = QFormLayout()
        form_layout.setSpacing(15)

        self.fecha = QDateEdit()
        self.fecha.setDate(QDate.currentDate())
        self.fecha.setCalendarPopup(True)

        self.maquina = QLineEdit()
        self.area = QLineEdit()

        self.turno = QComboBox()
        self.turno.addItems(["Mañana", "Tarde", "Noche"])

        form_layout.addRow("Fecha:", self.fecha)
        form_layout.addRow("Máquina:", self.maquina)
        form_layout.addRow("Área:", self.area)
        form_layout.addRow("Turno:", self.turno)

        main_layout.addLayout(form_layout)

#botón continuar

        self.btn_continuar = QPushButton("Continuar")
        self.btn_continuar.setObjectName("btnPrimary")
        self.btn_continuar.clicked.connect(self.validar)

        main_layout.addWidget(self.btn_continuar)
        main_layout.addStretch()

        self.setLayout(main_layout)

    def validar(self):
        if not self.maquina.text() or not self.area.text():
            QMessageBox.warning(self, "Error", "Completa todos los campos")
            return

        QMessageBox.information(self, "OK", "Datos guardados, continuar a preguntas")

    def mantener_al_frente(self):
        self.showNormal()
        self.raise_()
        self.activateWindow()

    