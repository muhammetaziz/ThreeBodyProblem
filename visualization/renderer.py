
import math

import numpy as np

from OpenGL.GL import *
from OpenGL.GLU import *

import config


class Renderer:

    def __init__(self, system, camera):

        self.system = system
        self.camera = camera

        self.trails = [
            [] for _ in self.system.bodies
        ]

        self.quadric = gluNewQuadric()

        gluQuadricNormals(
            self.quadric,
            GLU_SMOOTH
        )

        self.rng = np.random.default_rng(42)

        self.stars = self._generate_stars()

        self.initialize_opengl()

    def _generate_stars(self):

        directions = self.rng.normal(
            size=(config.STAR_COUNT, 3)
        )

        directions /= np.linalg.norm(
            directions,
            axis=1
        )[:, None]

        distances = self.rng.uniform(
            55.0,
            95.0,
            config.STAR_COUNT
        )

        return directions * distances[:, None]

    def initialize_opengl(self):

        glClearColor(
            *config.BACKGROUND_COLOR
        )

        glEnable(GL_DEPTH_TEST)

        glDepthFunc(GL_LEQUAL)

        glEnable(GL_BLEND)

        glBlendFunc(
            GL_SRC_ALPHA,
            GL_ONE_MINUS_SRC_ALPHA
        )

        glEnable(GL_LINE_SMOOTH)

        glEnable(GL_POINT_SMOOTH)

        glEnable(GL_LIGHTING)

        glEnable(GL_LIGHT0)

        glEnable(GL_COLOR_MATERIAL)

        glColorMaterial(
            GL_FRONT_AND_BACK,
            GL_AMBIENT_AND_DIFFUSE
        )

        glLightfv(
            GL_LIGHT0,
            GL_POSITION,
            (10.0, 15.0, 20.0, 1.0)
        )

        glLightfv(
            GL_LIGHT0,
            GL_DIFFUSE,
            (1.0, 1.0, 1.0, 1.0)
        )

        glLightfv(
            GL_LIGHT0,
            GL_AMBIENT,
            (0.18, 0.18, 0.22, 1.0)
        )

        glMaterialfv(
            GL_FRONT,
            GL_SPECULAR,
            (0.8, 0.8, 0.8, 1.0)
        )

        glMaterialf(
            GL_FRONT,
            GL_SHININESS,
            64.0
        )

    def resize(self, width, height):

        width = max(1, width)
        height = max(1, height)

        glViewport(
            0,
            0,
            width,
            height
        )

        glMatrixMode(GL_PROJECTION)

        glLoadIdentity()

        gluPerspective(
            45.0,
            width / height,
            0.1,
            200.0
        )

        glMatrixMode(GL_MODELVIEW)

    def update_trails(self):

        if not config.SHOW_TRAILS:
            return

        positions = self.system.get_positions()

        for i, position in enumerate(positions):

            trail = self.trails[i]

            if (
                len(trail) == 0
                or np.linalg.norm(position - trail[-1]) > 0.01
            ):

                trail.append(
                    position.copy()
                )

            if len(trail) > config.TRAIL_LENGTH:

                del trail[0]

    def clear_trails(self):

        self.trails = [
            [] for _ in self.system.bodies
        ]

    def apply_camera(self):

        yaw = math.radians(
            self.camera.yaw
        )

        pitch = math.radians(
            self.camera.pitch
        )

        distance = self.camera.distance

        x = (
            distance
            * math.cos(pitch)
            * math.sin(yaw)
        )

        y = (
            distance
            * math.sin(pitch)
        )

        z = (
            distance
            * math.cos(pitch)
            * math.cos(yaw)
        )

        glMatrixMode(GL_MODELVIEW)

        glLoadIdentity()

        gluLookAt(
            x, y, z,
            0, 0, 0,
            0, 1, 0
        )

    def draw_stars(self):

        if not config.SHOW_STARS:
            return

        glDisable(GL_LIGHTING)

        glPointSize(1.5)

        glBegin(GL_POINTS)

        for i, position in enumerate(self.stars):

            brightness = 0.45 + (
                (i % 5) * 0.1
            )

            glColor4f(
                brightness,
                brightness,
                brightness * 1.1,
                0.9
            )

            glVertex3fv(position)

        glEnd()

        glEnable(GL_LIGHTING)

    def draw_grid(self, size=30):

        if not config.SHOW_GRID:
            return

        glDisable(GL_LIGHTING)

        glLineWidth(1.0)

        glColor4f(
            0.18,
            0.23,
            0.35,
            0.35
        )

        glBegin(GL_LINES)

        for i in range(-size, size + 1):

            glVertex3f(i, 0, -size)
            glVertex3f(i, 0, size)

            glVertex3f(-size, 0, i)
            glVertex3f(size, 0, i)

        glEnd()

        glEnable(GL_LIGHTING)

    def draw_axes(self, length=5.0):

        if not config.SHOW_AXES:
            return

        glDisable(GL_LIGHTING)

        glLineWidth(2.0)

        glBegin(GL_LINES)

        glColor3f(1.0, 0.1, 0.1)

        glVertex3f(0, 0, 0)
        glVertex3f(length, 0, 0)

        glColor3f(0.1, 1.0, 0.1)

        glVertex3f(0, 0, 0)
        glVertex3f(0, length, 0)

        glColor3f(0.1, 0.4, 1.0)

        glVertex3f(0, 0, 0)
        glVertex3f(0, 0, length)

        glEnd()

        glEnable(GL_LIGHTING)

    def draw_trails(self):

        if not config.SHOW_TRAILS:
            return

        glDisable(GL_LIGHTING)

        glLineWidth(config.TRAIL_WIDTH)

        for i, trail in enumerate(self.trails):

            if len(trail) < 2:
                continue

            color = self.system.bodies[i].color

            glBegin(GL_LINE_STRIP)

            for index, position in enumerate(trail):

                alpha = (
                    index / max(1, len(trail) - 1)
                )

                alpha = 0.08 + 0.92 * alpha

                glColor4f(
                    color[0],
                    color[1],
                    color[2],
                    alpha
                )

                glVertex3fv(position)

            glEnd()

        glEnable(GL_LIGHTING)

    def draw_glow(self, body):

        if not config.SHOW_GLOW:
            return

        glDisable(GL_LIGHTING)

        glDepthMask(GL_FALSE)

        glPushMatrix()

        glTranslatef(
            *body.position
        )

        glBlendFunc(
            GL_SRC_ALPHA,
            GL_ONE
        )

        for scale, alpha in [
            (2.8, 0.025),
            (2.1, 0.045),
            (1.6, 0.075)
        ]:

            glColor4f(
                body.color[0],
                body.color[1],
                body.color[2],
                alpha
            )

            gluSphere(
                self.quadric,
                body.radius * scale,
                24,
                24
            )

        glPopMatrix()

        glBlendFunc(
            GL_SRC_ALPHA,
            GL_ONE_MINUS_SRC_ALPHA
        )

        glDepthMask(GL_TRUE)

        glEnable(GL_LIGHTING)

    def draw_bodies(self):

        for body in self.system.bodies:

            self.draw_glow(body)

            glPushMatrix()

            glTranslatef(
                *body.position
            )

            glColor3f(
                *body.color
            )

            gluSphere(
                self.quadric,
                body.radius,
                config.BODY_SEGMENTS,
                config.BODY_SEGMENTS
            )

            glPopMatrix()

    def render(self):

        glClear(
            GL_COLOR_BUFFER_BIT
            | GL_DEPTH_BUFFER_BIT
        )

        self.apply_camera()

        self.draw_stars()

        self.draw_grid()

        self.draw_axes()

        self.draw_trails()

        self.draw_bodies()

        self.update_trails()

    def cleanup(self):

        if self.quadric is not None:

            gluDeleteQuadric(
                self.quadric
            )

            self.quadric = None
