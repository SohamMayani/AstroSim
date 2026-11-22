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

class Draw:
    # Constuction
    def __init__(self):
        pass

    # Drawing Astornomical Object
    @staticmethod
    def obj(astroObj):

        # # Determining color
        # color = [1.0, 0.0, 1.0 - color[0]]
        # colorR = color[0]
        # colorG = color[1]
        # colorB = color[2]
        # glColor4f(colorR, colorG, colorB, 1.0)

        glBegin(GL_LINES)

        # Drawing lines
        for i in range(0, len(astroObj.get_shape.edges)):
            glVertex3fv(physo.addVector(physo.scaleVector(astroObj.get_shape.edges[i], astroObj._size), astroObj.get_position))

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