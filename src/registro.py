import os
from PyQt6.QtWidgets import *
from PyQt6.QtGui import *

class RegistrarUsuarioView(QDialog):
    
    def __init__(self):
        super().__init__()
        self.setModal(True)
        self.generar_formulario()

    def generar_formulario(self):
        # Configuración de fondo-color, tamaño, título, icono
        self.setPalette(QPalette(QColor(7, 14, 56)))
        self.setGeometry(600, 100, 500, 500)
        self.setWindowTitle("Registrarse")
        self.setWindowIcon(QIcon(os.path.join(os.path.dirname(__file__), "assets", "logo.jpg")))

        # Usuario
        user_label = QLabel(self)
        user_label.setText("Usuario:")
        user_label.setFont(QFont('Cambria', 13))
        user_label.move(85, 80)

        self.user_input = QLineEdit(self)
        self.user_input.resize(250, 24)
        self.user_input.move(175, 80)

        # Contraseña 1
        password1_label = QLabel(self)
        password1_label.setText("Contraseña:")
        password1_label.setFont(QFont('Cambria', 13))
        password1_label.move(85, 144)

        self.password1_input = QLineEdit(self)
        self.password1_input.resize(250, 24)
        self.password1_input.move(175, 144)
        self.password1_input.setEchoMode(QLineEdit.EchoMode.Password)

        # Contraseña 2
        password2_label = QLabel(self)
        password2_label.setText("Contraseña:")
        password2_label.setFont(QFont('Cambria', 13))
        password2_label.move(85, 204)

        self.password2_input = QLineEdit(self)
        self.password2_input.resize(250, 24)
        self.password2_input.move(175, 204)
        self.password2_input.setEchoMode(QLineEdit.EchoMode.Password)

        # Boton crear / cancelar
        create_button = QPushButton(self)
        create_button.setText("Crear")
        font = QFont('Cambria', 11)
        font.setBold(True)
        create_button.setFont(font)
        create_button.setStyleSheet("color: #000000")
        create_button.resize(150, 32)
        create_button.move(90, 300)
        create_button.clicked.connect(self.crear_usuario)

        cancel_button = QPushButton(self)
        cancel_button.setText("Cancelar")
        font = QFont('Cambria', 11)
        font.setBold(True)
        cancel_button.setFont(font)
        cancel_button.setStyleSheet("color: #000000")
        cancel_button.resize(150, 32)
        cancel_button.move(280, 300)
        cancel_button.clicked.connect(self.cancelar_creacion)

    def crear_usuario(self):
        user_path = os.path.join(os.path.dirname(__file__),"usuarios.txt")
        usuario = self.user_input.text()
        password1 = self.password1_input.text()
        password2 = self.password2_input.text()

        if password1 == '' or password2 == '' or usuario == '':
            QMessageBox.warning(self, 'Error', 'Por favor ingrese datos validos', 
            QMessageBox.StandardButton.Close, QMessageBox.StandardButton.Close)
        elif password1 != password2:
            QMessageBox.warning(self, 'Error', 'Las contraseñas no son iguales', 
            QMessageBox.StandardButton.Close, QMessageBox.StandardButton.Close)

        else:
            try:
                with open(user_path, 'a+') as f:
                    f.write(f'{usuario},{password1}\n')
                QMessageBox.information(self, 'Creación exitosa', 'Usuario creado correctamente', 
                QMessageBox.StandardButton.Ok, QMessageBox.StandardButton.Ok)
                self.close()
            except FileExistsError as e:
                QMessageBox.warning(self, 'Error', 'La base de datos de usuario no existe:{e}', 
                QMessageBox.StandardButton.Close, QMessageBox.StandardButton.Close)

    def cancelar_creacion(self):
        self.close()

