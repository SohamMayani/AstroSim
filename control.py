# Importing Libraries
import pygame
from pygame.locals import *
from OpenGL.GL import *
from OpenGL.GLU import *

# Importing from files
from physics import *

class Camera(PhysicalObjects):
    def __init__(self, position=None, focusObj=None):
        super().__init__(position)
        self._focusObject = self.initialFocusObject(focusObj)
        self._relativePos = self.initialVector(position, "relativePosition")
        self._position = self.addVector(self.get_focus_object.get_position, self._relativePos)
        glTranslatef(self.get_position[0], self.get_position[1], self.get_position[2])
        self._direction = [0, 0, 0]
        self.update_cam_dir()
        glRotatef(0.2, self.get_direction[0], self.get_direction[1], self.get_direction[2])

    # Static Methods for initialization
    @staticmethod
    def initialFocusObject(focusObj):
        if (focusObj is None):
            return Origin()
        else:
            if (not isinstance(focusObj, PhysicalObjects)):
                raise TypeError(f"Unable to focus camera on this object")
            return focusObj


    # Update Camera
    # Update render
    def updateCam(self):
        # print (f"{self.update_cam_dir()[0]}, {self.update_cam_dir()[1]}, {self.update_cam_dir()[2]}")
        glRotatef(1, self.update_cam_dir()[0], self.update_cam_dir()[1], self.update_cam_dir()[2])
        # print(f"{self.update_cam_pos()[0]}, {self.update_cam_pos()[1]}, {self.update_cam_pos()[2]}")
        glTranslatef(self.update_cam_pos()[0], self.update_cam_pos()[1], self.update_cam_pos()[2])

    # Update Camera Direction
    def update_cam_dir(self):
        # self.normalizeVector(self.directionTo(self.get_focus_object, self))
        camTick = self.subtractVector(self.normalizeVector(self.directionTo(self.get_focus_object, self)), self._direction)
        self._direction = self.addVector(self.get_direction, camTick)
        return camTick

    # Update Camera Position
    def update_cam_pos(self):
        camTick = self.subtractVector(self.get_focus_object.get_position, self.subtractVector(self.get_position, self.get_relativePos))
        self._position = self.addVector(self.get_focus_object.get_position, self.get_relativePos)
        return camTick

    # Class Methods


    # Mutators
    def set_focus_object(self, obj):
        self._focusObject = obj

    def set_direction(self, dirVector):
        self._direction = dirVector

    @property
    def get_focus_object(self):
        return self._focusObject

    @property
    def get_direction(self):
        return self._direction

    @property
    def get_relativePos(self):
        return self._relativePos