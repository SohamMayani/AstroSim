# Importing Libraries
import pygame
from pygame.locals import *
from OpenGL.GL import *
from OpenGL.GLU import *

# Importing from files
from astroObjects import *
from shapes import *
from physics import *
from control import *
from draw import *
from constants import const

def main():

    pygame.init()
    display = (1600, 900)
    # Tell Pygame we are using OpenGL for this window
    pygame.display.set_mode(display, DOUBLEBUF | OPENGL)

    # Configure the 3D Perspective Camera
    # gluPerspective(Field of View, Aspect Ratio, Near Clipping Plane, Far Clipping Plane)
    gluPerspective(45, (display[0] / display[1]), 0.1, 10 ** 7)


    # Create Physical Objects
        # Simulated Solar System
        # test = Star("Sun", "icosahedron", const.mass_sun, 100 * const.radius_sun, [0, 0, 0], [0, 0, 0])
        # test2 = Planet("Earth", "cube", const.mass_earth, 1000 * const.radius_earth, [const.dist_au, 0, 0], [0, 1.0, 0])
        # test3 = Moon("Moon", "octahedron", const.mass_moon, 1000 * const.radius_moon, [const.dist_au - const.dist_earthmoon, 0, 0], [0, 1.0, 0])
        # test4 = Planet("Mercury", "cube", const.mass_mercury, 1000 * const.radius_mercury, [const.dist_mercury, 0, 0], [0, 1.2, 0])
        # test5 = Planet("Venus", "cube", const.mass_venus, 1000 * const.radius_venus, [-const.dist_venus, 0, 0], [0, 1.2, 0])
        # test5 = Planet("Mars", "cube", const.mass_mars, 1000 * const.radius_mars, [const.dist_mars, 0, 0], [0, 1.1, 0])
        # test6 = Planet("Jupiter", "octahedron", const.mass_jupiter, 1000 * const.radius_jupiter, [-const.dist_jupiter, 0, 0], [0, -0.48, 0])
        # test7 = Planet("Saturn", "octahedron", const.mass_jupiter, 1000 * const.radius_saturn , [const.dist_saturn, 0, 0], [0, 0.36, 0])
        # test8 = Planet("Uranus", "octahedron", const.mass_uranus, 1000 * const.radius_uranus, [-const.dist_uranus, 0, 0], [0, -0.27, 0])
        # test9 = Planet("Neptune", "octahedron", const.mass_neptune, 1000 * const.radius_neptune, [const.dist_neptune, 0, 0], [0, 0.16, 0])
        # # test10 = Moon("2nd Star", "cube", 10 ** 22, 10 ** 3, [6 * const.dist_au, 3 * const.dist_au, 0], [0.0, 0.3, 0])
        # objList = [test, test2, test3, test4, test5, test6, test7, test8, test9, test10]
        # viewpoint = -90000
        # tickspeed = 1200

# Testing camera
    test = Star("centerObj", "icosahedron", const.mass_earth, const.radius_earth, [0, 0, 0], [0.3, 0.8, 0])
    test2 = Moon("orbitingObj", "octahedron", const.mass_moon, const.radius_moon, [const.dist_earthmoon, 0, 0], [0, -2, 0])
    test3 = Moon("2nd orbitingObj", "octahedron", 27 * const.mass_moon, 3 * const.radius_moon, [-0.9 * const.dist_earthmoon, 0, 0], [0, -2, 0])
    objList = [test, test2, test3]
    viewpoint = -9300
    tickspeed = 200


    # Create Camera
    origin = Origin()
    userPos = [0, 0, viewpoint]
    user = Camera(userPos)

    # Initialize draw function
    draw = Draw()

    clock = pygame.time.Clock()

    # Frame updates
    while True:
        # Allow user to close program (!IMPORTANT!)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                quit()
        
        # Clear the screen's color buffer and depth buffer before drawing the new frame
        glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)

        # user.updateCam()

        # Draw Origin
        draw.point(origin)

        # Update object physics
        # Pull towards each center of mass
        for i in range(0, len(objList)):
            for j in range(i + 1, len(objList)):
                objList[i].updateAstro(objList[j])
                objList[j].updateAstro(objList[i])

        objCoM = CenterOfMass(objList)
        draw.point(objCoM, 40)

        for k in range(0, len(objList)):
            draw.obj(objList[k])


        # Apply buffer frame to screen, and take screen into buffer
        pygame.display.flip()


        # FPS Limit
        clock.tick(tickspeed)

if __name__ == "__main__":
    main()
