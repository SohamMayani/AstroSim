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

def main():

    pygame.init()
    display = (1600, 900)
    # Tell Pygame we are using OpenGL for this window
    pygame.display.set_mode(display, DOUBLEBUF | OPENGL)

    # Configure the 3D Perspective Camera
    # gluPerspective(Field of View, Aspect Ratio, Near Clipping Plane, Far Clipping Plane)
    gluPerspective(45, (display[0] / display[1]), 0.1, 1250.0)


    
    # Create Physical Objects
    test = Star("Test", "icosahedron", 1, [0, 20, 0], [0.2, 0, 0])
    test2 = Star("Test2", "cube", 1, [15, 0, 0], [0, 0, 0])
    test3 = Star("Test3", "cube", 2, None, [-0.2, 0.1, 0])
    objList = [test, test2, test3]

    # Create Camera
    origin = Origin()
    # com = CenterOfMass(objList)
    userPos = [0, 0, -350]
    user = Camera(userPos)

    # Initialize draw function
    draw = Draw()

    clock = pygame.time.Clock()

    # The Continuous Game Loop
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                quit()
        
        # Clear the screen's color buffer and depth buffer before drawing the new frame
        glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)

        # Camera Control
        user.updateCam()

        # Draw Origin
        draw.point(origin)

        # Update object physics
        # Pull towards each center of mass
        for i in range(0, len(objList)):
            indivCenter = [objList[i], objList[(i + 1) % len(objList)]]
            objCoM = CenterOfMass(indivCenter)
            draw.point(objCoM)
            test.updateAstro(objCoM)
            test2.updateAstro(objCoM)
            test3.updateAstro(objCoM)
        test.drawObj()
        test2.drawObj()
        test3.drawObj()


        pygame.display.flip()
        clock.tick(30) # Limit the simulation to 60 FPS

if __name__ == "__main__":
    main()
