# Importing Libraries
import pygame
from pygame.locals import *
from OpenGL.GL import *
from OpenGL.GLU import *
import numpy as np
import math

# Importing from files
from shapes import *
from physics import *


class AstronomicalObject(PhysicalObjects):

    _classification = "unknown"
    shapeDict = {
        "cube": Cube,
        "icosahedron": Icosahedron,
        "octahedron": Octahedron,
        "point": Point
    }
    
    # Construction
    def __init__(self, name, shape="cube", size=1, position=None, momentum=None):
        if (not isinstance(name, str)):
            raise TypeError(f"Creating a {self._classification} requires a name")
        if (not isinstance(size, (int, float))):
            raise TypeError(f"The size of {name} must be a float or integer.")
        if (shape not in self.shapeDict):
            raise ValueError(f"Could not recognize shape of {name}. Try again with {list(self.shapeDict)}")

        self._name = name
        self._shape = self.shapeDict[shape]()
        self._size = size
        self._edges = np.array(self._shape.edges, dtype=float)
        super().__init__(position, momentum, self._size)

    # Instance Methods
    # Draw Astronomical Object
    def drawObj(self):
        glBegin(GL_LINES)
        for i in range(0, len(self._edges)):
            glVertex3fv(self.addVector(self.scaleVector(self._edges[i], self._size), self._position))
        glEnd()

    # Properties (getters + setters)
    @property
    def name(self):
        return self._name

    @property
    def classification(self):
        return self._classification

    @property
    def size(self):
        return self._size

    @size.setter
    def set_size(self, newSize):
        if (not isinstance(newSize, (int, float))):
            raise TypeError(f"Chaning the size of {self._name} requires an integer or float")
        self._size = newSize

class Star(AstronomicalObject):
    # Construction
    _classification = "star"

class Planet(AstronomicalObject):
    # Construction
    _classification = "planet"

class Moon(AstronomicalObject):
    # Construction
    _classification = "moon"
