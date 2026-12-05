# Importing Libraries
import pygame
from pygame.locals import *
from OpenGL.GL import *
from OpenGL.GLU import *
import numpy as np
import math

# Importing from files
from shapes import *
from physics import PhysicalObjects as physo
from astroObjects import *
from runtime import runtimeConst as const

class Draw:
    # Constuction
    def __init__(self):
        pass

    # Drawing Astornomical Object
    @staticmethod
    def obj(astroObj):

        glBegin(GL_LINES)

        # Determining color
        color = [1.0, 1.0, 1.0]
        colorB = color[2] * (0.999 ** ((1/3200) * astroObj.normOfVector(astroObj.get_velocity)))
        colorR = color[0] - (colorB ** (1/4))
        colorG = color[1] * 0.15
        glColor4f(colorR, colorG, colorB, 1.0)

        # Drawing lines
        for i in range(0, len(astroObj.get_shape.edges)):
            glVertex3fv(physo.addVector(physo.scaleVector(astroObj.get_shape.edges[i], astroObj._size * const.get_scale), astroObj.scaleVector(astroObj.get_position, const.get_scale)))

        glEnd()

    # Drawing Point objects
    @staticmethod
    def point(physicalObj, scale=1):
        point = Point()
        glBegin(GL_LINES)

        # Drawing lines
        for i in range(0, 6):
            glVertex3fv(physo.addVector(physicalObj.get_position, physo.scaleVector(point.edges[i], scale)))
        
        glEnd()