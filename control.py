# Importing Libraries
import pygame
import numpy as np
from pygame.locals import *
from OpenGL.GL import *
from OpenGL.GLU import *

# Importing from files
from physics import *

class Camera(PhysicalObjects):
    def __init__(self, focusObj=None, relPos=None, upDirection=[0, 0, 1]):
        self._focusObject = self.initialFocusObject(focusObj)
        self._relativePos = self.initialVector(relPos, "relativePosition")
        super().__init__(self.addVector(focusObj.get_position, self.get_relativePos))
        self._up = self.initialVector(upDirection, "upDirection")

        self.updateCam()

    # Static Methods for initialization
    @staticmethod
    def initialFocusObject(focusObj):
        if (focusObj is None):
            return Origin()
        if (not isinstance(focusObj, PhysicalObjects)):
            raise TypeError(f"Unable to focus camera on this object")
        return focusObj

    # Update Camera
    # Update render
    def updateCam(self, newRelativePos=None, focusObj=None):
        if ((focusObj is not None) and (isinstance(focusObj, PhysicalObjects))):
            self.set_focus_object(focusObj)
        if ((newRelativePos is not None) and (len(newRelativePos) == 3)):
            self.set_relativePos(newRelativePos)

        self.updateCamPosition()
        glMatrixMode(GL_MODELVIEW)
        glLoadIdentity()
        if (self.normalizeVector(self.get_position) == [0, 1, 0]):
            gluLookAt(*self.get_position, *self.get_focus_object.get_position, *[0, 0, -1])
        else:
            gluLookAt(*self.get_position, *self.get_focus_object.get_position, *self.get_up)

    # Update position
    def updateCamPosition(self):
        self._position = self.addVector(self.get_relativePos, self.get_focus_object.get_position)

    # Mutators
    def set_focus_object(self, obj):
        self._focusObject = obj

    def set_relativePos(self, newRelPos):
        self._relativePos = newRelPos

    @property
    def get_focus_object(self):
        return self._focusObject

    @property
    def get_direction(self):
        return self._direction

    @property
    def get_relativePos(self):
        return self._relativePos

    @property
    def get_up(self):
        return self._up