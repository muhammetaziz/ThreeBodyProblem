
import numpy as np


class Body:

    def __init__(
        self,
        name,
        mass,
        position,
        velocity,
        radius=0.3,
        color=(1.0, 1.0, 1.0)
    ):

        self.name = name

        self.mass = float(mass)

        self.position = np.asarray(
            position,
            dtype=np.float64
        ).copy()

        self.velocity = np.asarray(
            velocity,
            dtype=np.float64
        ).copy()

        self.radius = float(radius)

        self.color = tuple(color)

        if self.mass <= 0:
            raise ValueError("Mass must be positive.")

        if self.position.shape != (3,):
            raise ValueError("Position must have 3 coordinates.")

        if self.velocity.shape != (3,):
            raise ValueError("Velocity must have 3 coordinates.")

        if self.radius <= 0:
            raise ValueError("Radius must be positive.")

    @property
    def kinetic_energy(self):

        return 0.5 * self.mass * np.dot(
            self.velocity,
            self.velocity
        )

    @property
    def momentum(self):

        return self.mass * self.velocity

    def reset(self, position, velocity):

        self.position = np.asarray(
            position,
            dtype=np.float64
        ).copy()

        self.velocity = np.asarray(
            velocity,
            dtype=np.float64
        ).copy()

    def __repr__(self):

        return (
            f"Body(name={self.name}, "
            f"mass={self.mass}, "
            f"position={self.position})"
        )
