import sys
import os
from PyQt6.QtGui import *
from PyQt6.QtWidgets import *
from PyQt6.QtCore import *
from registro import RegistrarUsuarioView
from  ui.main_window import MainWindow #Aqui me quede


class Login(QMainWindow):
    login_successful = pyqtSignal()

    def __init__(self):
        super().__init__()
        self.inici_ventana()

    # Defino los valores de la ventana
    def inici_ventana(self):
        # Configuración de tamaño, título, icono
        self.setGeometry(600, 100, 500, 500)
        self.setMinimumSize(500, 500)
        self.setWindowTitle("INTEGRA")
        self.setWindowIcon(QIcon(os.path.join(os.path.dirname(__file__), "assets", "logo.jpg")))

        # Obtén las flags (banderas) actuales de la ventana.
        flags = self.windowFlags()
        
        # Deshabilita SÓLO el botón de maximizar.
        flags &= ~Qt.WindowType.WindowMaximizeButtonHint
        
        # Aplica las nuevas flags a la ventana.
        self.setWindowFlags(flags)

        # Configuración del Fondo.
        self.background_label = QLabel(self)
        pixmap = QPixmap(os.path.join(os.path.dirname(__file__), "assets", "integra.jpeg"))
        self.background_label.setPixmap(pixmap)
        self.background_label.setScaledContents(True)

        # Creamos un widget contenedor para poder aplicar layouts encima del fondo.
        self.main_container = QWidget(self)
        self.setCentralWidget(self.main_container)
        self.setCentralWidget(self.background_label)
        
        # Llamamos al formulario.
        self.formulario()
        
        # Muestra la ventana.
        self.show()
    
    def formulario(self):
        self.is_logged = False
        # Usuario
        user_label = QLabel(self)
        user_label.setText("Usuario:")
        user_label.setFont(QFont('Cambria', 13))
        user_label.setStyleSheet("color: #FFFFFF")
        user_label.move(85, 80)

        self.user_input = QLineEdit(self)
        self.user_input.resize(250, 24)
        self.user_input.move(175, 83)

        # Contraseña
        password_label = QLabel(self)
        password_label.setText("Contraseña:")
        password_label.setFont(QFont('Cambria', 13))
        password_label.setStyleSheet("color: #FFFFFF")
        password_label.move(85, 140)

        self.password_input = QLineEdit(self)
        self.password_input.resize(250, 24)
        self.password_input.move(175, 144)
        self.password_input.setEchoMode(QLineEdit.EchoMode.Password)
        
        # Check
        self.view_password = QCheckBox(self)
        self.view_password.setText("Ver Contraseña")
        font = QFont('Cambria', 11)
        font.setBold(True)
        self.view_password.setFont(font)
        self.view_password.setStyleSheet("color: #FFFFFF")
        self.view_password.move(83, 180)
        self.view_password.adjustSize()
        self.view_password.toggled.connect(self.pass_view)
        
        # Botones
        login_button = QPushButton(self)
        login_button.setText('Acceso')
        login_button.setFont(QFont('Cambria', 13))
        login_button.setFont(font)
        login_button.resize(320, 34)
        login_button.move(90, 260)
        login_button.clicked.connect(self.login_view)
        
        registre_button = QPushButton(self)
        registre_button.setText('Registrate')
        registre_button.setFont(QFont('Cambria', 13))
        registre_button.setFont(font)
        registre_button.resize(320, 34)
        registre_button.move(90, 327)
        registre_button.clicked.connect(self.registrar_usuario)

    def pass_view(self, clicked):
        if clicked:
            self.password_input.setEchoMode(
                QLineEdit.EchoMode.Normal
            )
        else:
            self.password_input.setEchoMode(
                QLineEdit.EchoMode.Password
            )

    def login_view(self):
        users = []
        user_path = os.path.join(os.path.dirname(__file__),"usuarios.txt")

        try:
            with open(user_path, 'r') as f:
                for linea in f:
                    users.append(linea.strip("\n"))
            login_info = f"{self.user_input.text()},{self.password_input.text()}"

            if login_info in users:
                self.is_logged = True
                self.close()
                self.open_main_window()
            
            else:
                QMessageBox.warning(self, "Error Message", "Credenciales incorrectas",
                QMessageBox.StandardButton.Close,
                QMessageBox.StandardButton.Close)

        except FileNotFoundError as e:
                QMessageBox.warning(self, "Error Message", "Base de datos de usuario no encontrada: {e}",
                QMessageBox.StandardButton.Close,
                QMessageBox.StandardButton.Close)
        except FileNotFoundError as e:
                QMessageBox.warning(self, "Error Message", "Error en el servidor: {e}",
                QMessageBox.StandardButton.Close,
                QMessageBox.StandardButton.Close)

    def registrar_usuario(self):
        self.new_user = RegistrarUsuarioView()
        self.new_user.show()

    def open_main_window(self):
        self.main_window = MainWindow()
        self.main_window.show()

if __name__ == '__main__':
    app = QApplication(sys.argv)
    login = Login()
    sys.exit(app.exec())