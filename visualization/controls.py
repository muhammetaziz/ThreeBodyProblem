
import math
import pygame
import config


class Camera:
    def __init__(self):
        self.yaw = 35.0
        self.pitch = 25.0
        self.distance = config.CAMERA_DISTANCE

        self.dragging = False
        self.last_mouse_position = None

        # Tek tuşla değiştirilecek simülasyon hızları.
        self.speed_levels = [
            0.25,
            0.5,
            1.0,
            2.0,
            4.0,
            8.0,
            16.0,
            32.0
        ]

        self.speed_index = 2

    def handle_event(self, event, engine):

        if event.type == pygame.KEYDOWN:

            if event.key == pygame.K_ESCAPE:
                return False

            elif event.key == pygame.K_SPACE:
                engine.toggle_pause()

            elif event.key == pygame.K_r:
                engine.reset()

            # Integrator selection
            elif event.key == pygame.K_1:
                engine.set_integrator("rk4")

            elif event.key == pygame.K_2:
                engine.set_integrator("leapfrog")

            elif event.key == pygame.K_3:
                engine.set_integrator("dop853")

            # Tek tuşla hız değiştirme
            elif event.key == pygame.K_v:
                self.speed_index = (
                    self.speed_index + 1
                ) % len(self.speed_levels)

                engine.speed = self.speed_levels[self.speed_index]

            # Trail toggle
            elif event.key == pygame.K_t:
                config.SHOW_TRAILS = not config.SHOW_TRAILS

            # Glow toggle
            elif event.key == pygame.K_g:
                config.SHOW_GLOW = not config.SHOW_GLOW

        elif event.type == pygame.MOUSEBUTTONDOWN:

            if event.button == 1:
                self.dragging = True
                self.last_mouse_position = event.pos

            elif event.button == 4:
                self.zoom(-1)

            elif event.button == 5:
                self.zoom(1)

        elif event.type == pygame.MOUSEBUTTONUP:

            if event.button == 1:
                self.dragging = False
                self.last_mouse_position = None

        elif event.type == pygame.MOUSEMOTION:

            if self.dragging:
                x, y = event.pos

                if self.last_mouse_position is not None:
                    old_x, old_y = self.last_mouse_position

                    dx = x - old_x
                    dy = y - old_y

                    self.yaw += dx * config.CAMERA_ROTATION_SPEED
                    self.pitch -= dy * config.CAMERA_ROTATION_SPEED

                    self.pitch = max(
                        -89.0,
                        min(89.0, self.pitch)
                    )

                self.last_mouse_position = event.pos

        elif event.type == pygame.MOUSEWHEEL:

            self.zoom(-event.y)

        return True

    def zoom(self, direction):

        self.distance += (
            direction * config.CAMERA_ZOOM_SPEED
        )

        self.distance = max(
            config.CAMERA_MIN_DISTANCE,
            min(config.CAMERA_MAX_DISTANCE, self.distance)
        )

    def get_position(self):

        yaw = math.radians(self.yaw)
        pitch = math.radians(self.pitch)

        x = self.distance * math.cos(pitch) * math.sin(yaw)
        y = self.distance * math.sin(pitch)
        z = self.distance * math.cos(pitch) * math.cos(yaw)

        return x, y, z
