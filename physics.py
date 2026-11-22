# Importing Libraries
import pygame
from pygame.locals import *
from OpenGL.GL import *
from OpenGL.GLU import *
import numpy as np
import math

# Importing from files
from constants import const

class PhysicalObjects():

    # Construction
    def __init__(self, position=None, velocity=None, mass=None):
        self._position = self.initialVector(position, "position")
        self._velocity = self.initialVector(velocity, "velocity")
        self._mass = self.initialScalar(mass, "mass")

    # Static Methods for initialization
    @staticmethod
    def initialVector(vector, vectorType):
        if (vector is None):
            return [0.0, 0.0, 0.0]
        else:
            if (len(vector) != 3):
                raise ValueError(f"A {vectorType} vector can only have 3 values")
            v0 = []
            for i in range(len(vector)):
                v0.append(vector[i])
        return v0

    @staticmethod
    def initialScalar(scalar, scalarType):
        if (scalarType == "mass"):
            if (scalar is None):
                return const.mass_sun
            else:
                return scalar
            
    # Update Astronomical Object
    def updateAstro(self, otherObj):
        # Calculating Gravitational Force
        # gravDist = self.subtractVector(otherObj.get_position, self.get_position)
        gravRadius = self.normOfVector(self.directionTo(otherObj, self))
        gravAcceleration = (const.gravity * otherObj.get_mass) / (gravRadius ** 2)
        self._velocity = self.addVector(self._velocity, self.scaleVector(self.normalizeVector(self.directionTo(otherObj, self)), gravAcceleration))
        self._position = self.addVector(self._position, self._velocity)

        # self._velocity = self.addVector(self._velocity, self.scaleVector(self.scaleVector(gravDist, 1 / (self.normOfVector(gravDist) ** 2)), 1 / self.get_mass))
        # self._velocity = self.addVector(self._velocity, self.scaleVector(self._position, -0.001))

    # Static Methods
    # Vector changes
    @staticmethod
    def addVector(v1, v2):
        if (len(v1) != len(v2)):
            raise ValueError(f"Cannot add vectors of different lengths:\n{v1} and {v2}")
        v0 = []
        for i in range(0, len(v1)):
            v0.append(v1[i] + v2[i])
        return v0

    @staticmethod
    def scaleVector(v1, scalar):
        v0 = []
        for i in range(0, len(v1)):
            v0.append(scalar * v1[i])
        return v0

    @staticmethod
    def subtractVector(v1, v2):
        v0 = PhysicalObjects.addVector(v1, PhysicalObjects.scaleVector(v2, -1))
        return v0
    
    # Create direction vector from obj1 to obj2
    @staticmethod
    def directionTo(objTo, objFrom):
        if ((not isinstance(objFrom, PhysicalObjects)) or (not isinstance(objTo, PhysicalObjects))):
            raise ValueError("Both inputs must be physical objects")
        direction = []
        for i in range(0, 3):
            direction.append(objTo.get_position[i] - objFrom.get_position[i])
        return direction

    # Find the norm of a vector
    @staticmethod
    def normOfVector(vector):
        sqNorm = 0
        for i in range(0, len(vector)):
            sqNorm += vector[i] ** 2
        norm = math.sqrt(sqNorm)
        return norm

    # Normalize Vector
    @staticmethod
    def normalizeVector(vector):
        normalVector = PhysicalObjects.scaleVector(vector, 1 / PhysicalObjects.normOfVector(vector))
        return normalVector

    # Center of mass of system
    @staticmethod
    def massCenter(sysList):
        sysMass = 0
        centerOfMass = [0.0, 0.0, 0.0]
        for i in range(0, len(sysList)):
            centerOfMass = PhysicalObjects.addVector(
                centerOfMass, PhysicalObjects.scaleVector(sysList[i].get_position, sysList[i].get_mass)
            )
            sysMass += sysList[i].get_mass
        if (sysMass <= 0):
            raise ValueError(f"Could not determine a center of nonpositive masses")
        centerOfMass = PhysicalObjects.scaleVector(centerOfMass, 1 / sysMass)
        return centerOfMass

    # Properties
    @property
    def get_position(self):
        return self._position

    @property
    def get_velocity(self):
        return self._velocity

    @property
    def get_mass(self):
        return self._mass

class Origin(PhysicalObjects):
    # Construction
    def __init__(self, position=None):
        origin = self.initialVector(position, "origin")
        super().__init__(origin, [0.0, 0.0, 0.0], 0.0)

class CenterOfMass(PhysicalObjects):
    # Construction
    def __init__(self, objList):
        if (len(objList) > 1):
            if (not (isinstance(objList, list) and (isinstance(objList[0], PhysicalObjects)))):
                raise TypeError(f"Cannot determine the center of mass of non-physical objects")
        else:
            raise ValueError("No reason to calculate a center of mass for a system with <2 objects")
        super().__init__(self.massCenter(objList), [0.0, 0.0, 0.0], 0.0)