
import config

from physics.integrator import Integrator
from utils.metrics import SimulationMetrics


class SimulationEngine:

    def __init__(self, system):

        self.system = system

        self.integrator = Integrator(system)

        self.metrics = SimulationMetrics(system)

        self.paused = False

        self.simulation_speed = config.SIMULATION_SPEED

        self.time_step = config.TIME_STEP

        self.accumulator = 0.0

        self.max_steps_per_frame = 1000

        self.collision_message = None

    def start(self):

        if not self.system.collision_detected:
            self.paused = False

    def pause(self):

        self.paused = True

    def toggle_pause(self):

        if self.system.collision_detected:
            return

        self.paused = not self.paused

    def set_speed(self, speed):

        self.simulation_speed = max(0.05, min(float(speed), 50.0))

    def change_speed(self, factor):

        self.set_speed(self.simulation_speed * factor)

    def set_integrator(self, method):

        self.integrator.set_method(method)

    def reset(self):

        self.system.reset()

        self.accumulator = 0.0

        self.collision_message = None

        self.metrics.reset_reference()

    def update(self, frame_time):

        if self.paused:
            return

        frame_time = min(frame_time, 0.1)

        self.accumulator += frame_time * self.simulation_speed

        steps = 0

        while self.accumulator >= self.time_step and steps < self.max_steps_per_frame:

            self.integrator.step(self.time_step)

            self.system.update_time(self.time_step)

            self.accumulator -= self.time_step

            steps += 1

            collision = self.system.detect_collision()

            collision = self.system.detect_collision()
            if collision is not None:
                self.system.resolve_collision(collision)
                self.collision_message = (
                    f"Collision resolved: " f"{collision[0] + 1} - {collision[1] + 1}"
                )

            if config.COLLISION_PAUSE:
                self.pause()

        if steps >= self.max_steps_per_frame:

            self.accumulator = min(self.accumulator, self.time_step)

    def get_status(self):

        return {
            "paused": self.paused,
            "speed": self.simulation_speed,
            "time": self.system.time,
            "integrator": self.integrator.method,
            "collision": self.collision_message,
            "metrics": self.metrics.snapshot(),
        }
