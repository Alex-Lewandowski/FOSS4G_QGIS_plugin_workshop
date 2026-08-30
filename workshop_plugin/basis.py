from PyQt6.QtCore import *
from PyQt6.QtGui import *
from PyQt6.QtWidgets import *

from .buffer_logic import BufferTool

class MyPlugin:

    def __init__(self, iface):
        self.iface = iface


    def initGui(self):
        print("Plugin is added...")

        # Create an action (submenu)
        self.startButton = QAction("Show interface", self.iface.mainWindow())

        # Add action to plugin menu
        self.iface.addPluginToMenu("FOSS4G Plugin", self.startButton)

        # Link action to logic
        self.startButton.triggered.connect(self.showInterface)

    def unload(self):
        print("Plugin is removed...")

        # Remove action(s)
        self.iface.removePluginMenu("FOSS4G Plugin", self.startButton)

    def showInterface(self):

        self.bufferInterface = BufferTool(self.iface.mainWindow(), self.iface)

        self.bufferInterface.show()

