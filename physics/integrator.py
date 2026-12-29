
import numpy as np

from scipy.integrate import solve_ivp

import config


class Integrator:

    def __init__(self, system, method=None):

        self.system = system

        self.method = (
            method or config.INTEGRATOR
        ).lower()

        self.methods = [
            "rk4",
            "leapfrog",
            "dop853"
        ]

        if self.method not in self.methods:
            raise ValueError(
                f"Unsupported integrator: {self.method}"
            )

        self.last_evaluations = 0

    def set_method(self, method):

        method = method.lower()

        if method not in self.methods:
            raise ValueError(
                f"Unsupported integrator: {method}"
            )

        self.method = method

    def step(self, dt):

        if self.method == "rk4":

            self._rk4(dt)

        elif self.method == "leapfrog":

            self._leapfrog(dt)

        elif self.method == "dop853":

            self._dop853(dt)

    def _rk4(self, dt):

        y = self.system.get_state()

        f = self.system.derivative

        k1 = f(0.0, y)

        k2 = f(
            0.0,
            y + 0.5 * dt * k1
        )

        k3 = f(
            0.0,
            y + 0.5 * dt * k2
        )

        k4 = f(
            0.0,
            y + dt * k3
        )

        new_state = y + (
            dt / 6.0
        ) * (
            k1 + 2 * k2 + 2 * k3 + k4
        )

        self.system.set_state(new_state)

        self.last_evaluations = 4

    def _leapfrog(self, dt):

        positions = self.system.get_positions()

        velocities = self.system.get_velocities()

        acceleration = self.system.get_accelerations(
            positions
        )

        # Kick
        half_velocities = (
            velocities + 0.5 * dt * acceleration
        )

        # Drift
        new_positions = (
            positions + dt * half_velocities
        )

        # New acceleration
        new_acceleration = self.system.get_accelerations(
            new_positions
        )

        # Kick
        new_velocities = (
            half_velocities
            + 0.5 * dt * new_acceleration
        )

        self.system.set_positions(new_positions)

        self.system.set_velocities(new_velocities)

        self.last_evaluations = 2

    def _dop853(self, dt):

        initial_state = self.system.get_state()

        result = solve_ivp(
            self.system.derivative,
            (0.0, dt),
            initial_state,
            method="DOP853",
            rtol=config.RELATIVE_TOLERANCE,
            atol=config.ABSOLUTE_TOLERANCE
        )

        if not result.success:

            raise RuntimeError(
                f"DOP853 failed: {result.message}"
            )

        self.system.set_state(
            result.y[:, -1]
        )

        self.last_evaluations = result.nfev
