
import sys

import pygame

from pygame.locals import DOUBLEBUF, OPENGL, RESIZABLE

import config

from physics.system import ThreeBodySystem
from simulation.engine import SimulationEngine
from visualization.renderer import Renderer
from visualization.controls import Camera


def main():

    pygame.init()

    pygame.display.set_caption(
        config.WINDOW_TITLE
    )

    pygame.display.gl_set_attribute(
        pygame.GL_DEPTH_SIZE,
        24
    )

    pygame.display.gl_set_attribute(
        pygame.GL_DOUBLEBUFFER,
        1
    )

    pygame.display.set_mode(
        (
            config.WINDOW_WIDTH,
            config.WINDOW_HEIGHT
        ),
        DOUBLEBUF | OPENGL | RESIZABLE
    )

    system = ThreeBodySystem()

    engine = SimulationEngine(system)

    camera = Camera()

    renderer = Renderer(
        system,
        camera
    )

    renderer.resize(
        config.WINDOW_WIDTH,
        config.WINDOW_HEIGHT
    )

    clock = pygame.time.Clock()

    running = True

    print("=" * 55)
    print("THREE BODY PROBLEM SIMULATOR")
    print("=" * 55)

    print("Bodies:", len(system.bodies))
    print("Integrator:", engine.integrator.method)
    print("Gravity:", config.GRAVITATIONAL_CONSTANT)
    print("Softening:", config.SOFTENING)

    print("=" * 55)
    print("SPACE : Pause / Resume")
    print("R     : Reset")
    print("1     : RK4")
    print("2     : Leapfrog")
    print("3     : DOP853")
    print("+/-   : Simulation Speed")
    print("T     : Toggle Trails")
    print("G     : Toggle Glow")
    print("MOUSE : Rotate Camera")
    print("WHEEL : Zoom")
    print("ESC   : Exit")
    print("=" * 55)

    try:

        while running:

            frame_time = clock.tick(
                config.FPS
            ) / 1000.0

            for event in pygame.event.get():

                if event.type == pygame.QUIT:

                    running = False

                elif event.type == pygame.VIDEORESIZE:

                    renderer.resize(
                        event.w,
                        event.h
                    )

                else:

                    if not camera.handle_event(
                        event,
                        engine
                    ):

                        running = False

            engine.update(frame_time)

            if system.time == 0.0:

                renderer.clear_trails()

            renderer.render()

            pygame.display.flip()

            status = engine.get_status()

            metrics = status["metrics"]

            state = (
                "PAUSED"
                if status["paused"]
                else "RUNNING"
            )

            collision = (
                f" | {status['collision']}"
                if status["collision"]
                else ""
            )

            pygame.display.set_caption(
                f"Three Body Simulator | "
                f"{state} | "
                f"Time: {status['time']:.3f} | "
                f"Speed: {status['speed']:.2f}x | "
                f"Integrator: {status['integrator']} | "
                f"Energy Error: "
                f"{metrics['energy_error_percent']:.6f}%"
                f"{collision}"
            )

    except KeyboardInterrupt:

        print("Simulation interrupted.")

    finally:

        renderer.cleanup()

        pygame.quit()

        sys.exit(0)


if __name__ == "__main__":

    main()
