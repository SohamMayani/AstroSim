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
from runtime import runtimeConst as const

def main():

    pygame.init()
    display = (1600, 900)
    # Tell Pygame we are using OpenGL for this window
    pygame.display.set_mode(display, DOUBLEBUF | OPENGL)

    # Configure the 3D Perspective Camera
    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()
    # gluPerspective(Field of View, Aspect Ratio, Near Clipping Plane, Far Clipping Plane)
    gluPerspective(45, (display[0] / display[1]), 0.1, 10 ** 9)
    glMatrixMode(GL_MODELVIEW)

    # Determine scale and time
    const.set_scale(-5)
    const.set_time(2)

    # Create Physical Objects
    # Simulated Solar System
    test = Star("Sun", "icosahedron", const("mass_sun"), 3 * const("radius_sun"), [0, 0, 0], [0, 0, 0])
    test2 = Planet("Earth", "cube", const("mass_earth"), 240 * const("radius_earth"), [const("dist_au"), 0, 0], [0, 4.5 * (10 ** 6), 0])
    test3 = Moon("Moon", "octahedron", const("mass_moon"), 500 * const("radius_moon"), [const("dist_au") - const("dist_earthmoon"), 0, 0], [0, 4.4 * (10 ** 6), 0])
    test4 = Planet("Mercury", "cube", const("mass_mercury"), 240 * const("radius_mercury"), [const("dist_mercury"), 0, 0], [0, 5.3  * (10 ** 6), 0])
    test5 = Planet("Venus", "cube", const("mass_venus"), 240 * const("radius_venus"), [-const("dist_venus"), 0, 0], [0, -3.535  * (10 ** 6), -3.535 * (10 ** 6)])
    test6 = Planet("Mars", "cube", const("mass_mars"), 240 * const("radius_mars"), [const("dist_mars"), 0, 0], [0, 3.1  * (10 ** 6), 0])
    # test7 = Planet("Jupiter", "octahedron", const("mass_jupiter"), 100 * const("radius_jupiter"), [-const("dist_jupiter"), 0, 0], [0, -0.48  * (10 ** 6), 0])
    # test8 = Planet("Saturn", "octahedron", const("mass_saturn"), 100 * const("radius_saturn"), [const("dist_saturn"), 0, 0], [0, 0.36 * (10 ** 6), 0])
    # test9 = Planet("Uranus", "octahedron", const("mass_uranus"), 100 * const("radius_uranus"), [-const("dist_uranus"), 0, 0], [0, -0.27 * (10 ** 6), 0])
    # test10 = Planet("Neptune", "octahedron", const("mass_neptune"), 100 * const("radius_neptune"), [const("dist_neptune"), 0, 0], [0, 0.16 * (10 ** 6), 0])
    # test11 = Moon("2nd Star", "cube", 10 ** 22, 10 ** 2, [5 * const("dist_au"), 4 * const("dist_au"), 0], [0.0, 0.3 * (10 ** 6), 0])
    objList = [test, test2, test3, test4, test5, test6]
    viewpoint = -3000000
    tickspeed = 1200

    # Testing camera
    # test = Star("centerObj", "cube", const("mass_earth"), const("radius_earth"), [0, 0, 0], [56000, -10000, 0])
    # test2 = Moon("orbitingObj", "octahedron", const("mass_moon"), const("radius_moon"), [const("dist_earthmoon"), 0, 0], [0, -230000, 0])
    # test3 = Moon("2nd orbitingObj", "octahedron", 6 * const("mass_moon"), 3 * const("radius_moon"), [-0.9 * const("dist_earthmoon"), 0, 0], [0, 50000, 0])
    # test4 = Moon("disrupter", "icosahedron", (1/2) * const("mass_earth"), (3/4) * const("radius_earth"), [0, const("dist_earthmoon"), 0], [-100000, 3000, 0])
    # objList = [test, test2, test3, test4]
    # viewpoint = -10000
    # tickspeed = 200

    # Create Camera
    origin = Origin()
    userRelPosition = [1 * viewpoint, 1 * viewpoint, viewpoint]
    # userRelPosition = [0, 0, viewpoint]
    user = Camera(origin, userRelPosition)
    temptime = 0

    # Initialize draw function
    draw = Draw()

    # Stars clock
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

        # Draw Origin
        draw.point(origin)

        # Determining camera position
        user.updateCam()
        user.set_relativePos(userRelPosition)
        userRelPosition = [1 * viewpoint, 1 * viewpoint, (math.cos(temptime) ** 4) * viewpoint]
        temptime += 0.0002

        # Showing axis of orbital rotation
        glBegin(GL_LINES)
        glColor4f(0.4, 0.4, 0.4, 1.0)
        glVertex3fv([0.07 * viewpoint, 0.07 * viewpoint, 0.07 * viewpoint])
        glVertex3fv([-0.07 * viewpoint, -0.07 * viewpoint, -0.07 * viewpoint])
        glEnd()

        # Update object physics
        # Update object velocities
        for i in range(0, len(objList)):
            for j in range(i + 1, len(objList)):
                objList[i].updateVelocity(objList[j])
                objList[j].updateVelocity(objList[i])

        # Update object positions
        for k in range(0, len(objList)):
            for l in range(k + 1, len(objList)):
                objList[k].updatePosition()
                objList[l].updatePosition()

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
