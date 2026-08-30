from PyQt6.QtCore import *
from PyQt6.QtGui import *
from PyQt6.QtWidgets import *

from PyQt6 import uic

import os
import processing

plugin_path = os.path.dirname(__file__)

ui_path = os.path.join(plugin_path, "buffer.ui")

# compile ui to python
WIDGET, BASE = uic.loadUiType(ui_path)

class BufferTool(WIDGET, BASE):

    def __init__(self, parent, iface):
        self.iface = iface

        # initialize the GUI
        QDialog.__init__(self, parent)
        self.setupUi(self)

        # connect method(s) to button
        self.BtnRun.clicked.connect(self.run_buffer)

    def run_buffer(self):
        radius = self.inputRadius.value()
        layer = self.iface.activeLayer()

        processing.runAndLoadResults("native:buffer", {
            'INPUT': layer,
            'DISTANCE':radius,
            'SEGMENTS':20,
            'END_CAP_STYLE':0,
            'JOIN_STYLE':0,
            'MITER_LIMIT':2,
            'DISSOLVE':False,
            'SEPARATE_DISJOINT':False,
            'OUTPUT':'TEMPORARY_OUTPUT'
            }
        )