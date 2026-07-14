import sys
import warnings
# Suppress DeprecationWarnings
warnings.filterwarnings("ignore", category=DeprecationWarning)
from PyQt5.QtWidgets import QApplication, QTabWidget, QDialog, QMessageBox, QTableWidgetItem, QFileDialog
import mysql.connector
from datetime import datetime
from finalExpDialog import Ui_Dialog
from mainwindow import Ui_MainWindow

class MainApp(QTabWidget, Ui_MainWindow):
    china = 1

if __name__ == "__main__":
    # Create the application instance
    app = QApplication(sys.argv)
    
    # Create and show the main window
    window = MainApp()
    window.show()
    
    # Run the application event loop
    sys.exit(app.exec_())