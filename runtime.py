# Importing Libraries
import pygame
from pygame.locals import *
from OpenGL.GL import *
from OpenGL.GLU import *
import numpy as np
import math

# Importing from files
from constants import defaultConstants

class RuntimeConstants:
    def __init__(self, scaleFactor=0, time_coef=1):
        self._time = time_coef
        self._scale = 10 ** scaleFactor

    def __call__(self, key):
        if (getattr(defaultConstants, key, None) is None):
            raise ValueError(f"There is no constant called {key}. Please check the call")
        return getattr(defaultConstants, key)
    
    # Accessors
    @property
    def get_time(self):
        return self._time

    @property
    def get_scale(self):
        return self._scale

    # Mutators
    def set_time(self, newTime):
        self._time = newTime

    def set_scale(self, newScaleFactor):
        self._scale = 10 ** newScaleFactor

runtimeConst = RuntimeConstants()