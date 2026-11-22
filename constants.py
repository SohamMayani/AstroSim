# Importing Libraries
import pygame
from pygame.locals import *
from OpenGL.GL import *
from OpenGL.GLU import *
import numpy as np
import math
from dataclasses import dataclass, fields

# Physical Constants
@dataclass(frozen=True, slots=True)
class PhysicalConstants:
    _scale = 10.0 ** -5

    # Equation Constants
    gravity: float = 6.67 * (10 ** -11)

    # Mass constants
    mass_sun: float = 1.9884 * (10 ** 30)
    mass_earth: float = 5.9722 * (10 ** 24)
    mass_moon: float = 7.35 * (10 ** 22)
    mass_mercury: float = 3.301 * (10 ** 23)
    mass_venus: float = 4.8673 * (10 ** 24)
    mass_mars: float = 6.41693 * (10 ** 23)
    mass_jupiter: float = 1.899 * (10 ** 27)
    mass_saturn: float = 5.683 * (10 ** 26)
    mass_uranus: float = 8.681 * (10 ** 25)
    mass_neptune: float = 1.0241 * (10 ** 26)

    # Distance constants
    dist_au: float = 1.496 * (10 ** 11)
    dist_earthmoon: float = 3.844 * (10 ** 8)
    dist_mercury: float = 5.79 * (10 ** 10)
    dist_venus: float = 1.082 * (10 ** 11)
    dist_mars: float = 2.28 * (10 ** 11)
    dist_jupiter: float = 7.785 * (10 ** 11)
    dist_saturn: float = 1.43 * (10 ** 12)
    dist_uranus: float = 2.867043 * (10 ** 12)
    dist_neptune: float = 4.515 * (10 ** 12)


    # Radius constants
    radius_sun: float = 6.957 * (10 ** 8)
    radius_earth: float = 6.371 * (10 ** 6)
    radius_moon: float = 1.7374 * (10 ** 6)
    radius_mercury: float = 2.4397 * (10 ** 6)
    radius_venus: float = 6.0518 * (10 ** 6)
    radius_mars: float = 3.3895 * (10 ** 6)
    radius_jupiter: float = 6.9911 * (10 ** 7)
    radius_saturn: float = 5.8232 * (10 ** 7)
    radius_uranus: float = 2.5362 * (10 ** 7)
    radius_neptune: float = 2.4622 * (10 ** 7)

    def __post_init__(self):
        for constant in fields(self):
            object.__setattr__(self, constant.name, getattr(self, constant.name) * self._scale)

const = PhysicalConstants()