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
        glBegin(GL_LINES)
        for i in range(0, len(astroObj._edges)):
            glVertex3fv(physo.addVector(physo.scaleVector(astroObj._edges[i], astroObj._size), astroObj._position))
        glEnd()

    # Drawing Point objects
    @staticmethod
    def point(physicalObj):
        point = Point()
        glBegin(GL_LINES)
        for i in range(0, 6):
            glVertex3fv(physo.addVector(physicalObj._position, point.edges[i]))
        glEnd()