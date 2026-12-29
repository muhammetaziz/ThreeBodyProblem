
import numpy as np

import config

from .body import Body
from .gravity import (
    calculate_accelerations,
    calculate_pairwise_distances
)


class ThreeBodySystem:

    def __init__(self, bodies=None):

        if bodies is None:
            bodies = [
                Body(**body_data)
                for body_data in config.INITIAL_BODIES
            ]

        if len(bodies) != 3:
            raise ValueError(
                "ThreeBodySystem requires exactly 3 bodies."
            )

        self.bodies = bodies

        self.masses = np.array(
            [body.mass for body in bodies],
            dtype=np.float64
        )

        self.radii = np.array(
            [body.radius for body in bodies],
            dtype=np.float64
        )

        self.initial_positions = self.get_positions().copy()
        self.initial_velocities = self.get_velocities().copy()

        self.time = 0.0

        self.collision_detected = False
        self.collision_pair = None

    def get_positions(self):

        return np.array(
            [body.position for body in self.bodies],
            dtype=np.float64
        )

    def get_velocities(self):

        return np.array(
            [body.velocity for body in self.bodies],
            dtype=np.float64
        )

    def set_positions(self, positions):

        for body, position in zip(self.bodies, positions):

            body.position = np.asarray(
                position,
                dtype=np.float64
            ).copy()

    def set_velocities(self, velocities):

        for body, velocity in zip(self.bodies, velocities):

            body.velocity = np.asarray(
                velocity,
                dtype=np.float64
            ).copy()

    def get_accelerations(self, positions=None):

        if positions is None:
            positions = self.get_positions()

        return calculate_accelerations(
            positions,
            self.masses,
            config.GRAVITATIONAL_CONSTANT,
            config.SOFTENING
        )

    def get_state(self):

        return np.concatenate((
            self.get_positions().flatten(),
            self.get_velocities().flatten()
        ))

    def set_state(self, state):

        state = np.asarray(
            state,
            dtype=np.float64
        )

        if state.shape != (18,):
            raise ValueError(
                "State must contain 18 values."
            )

        self.set_positions(
            state[:9].reshape(3, 3)
        )

        self.set_velocities(
            state[9:].reshape(3, 3)
        )

    def derivative(self, t, state):

        positions = state[:9].reshape(3, 3)
        velocities = state[9:].reshape(3, 3)

        accelerations = self.get_accelerations(
            positions
        )

        return np.concatenate((
            velocities.flatten(),
            accelerations.flatten()
        ))

    def update_time(self, dt):

        self.time += dt

    def center_of_mass(self):

        return np.average(
            self.get_positions(),
            axis=0,
            weights=self.masses
        )

    def center_velocities(self):

        return np.average(
            self.get_velocities(),
            axis=0,
            weights=self.masses
        )

    def pairwise_distances(self):

        return calculate_pairwise_distances(
            self.get_positions()
        )

    def minimum_distance(self):

        distances = self.pairwise_distances()

        return float(
            np.min(
                distances[np.triu_indices(3, k=1)]
            )
        )

    def detect_collision(self):

        if not config.ENABLE_COLLISION:
            return None

        distances = self.pairwise_distances()

        for i in range(3):

            for j in range(i + 1, 3):

                collision_distance = (
                    self.radii[i] + self.radii[j]
                ) * config.COLLISION_DISTANCE_FACTOR

                if distances[i, j] <= collision_distance:

                    self.collision_detected = True

                    self.collision_pair = (i, j)

                    return self.collision_pair

        return None
def resolve_collision(self, pair):
    if pair is None:
        return

    i, j = pair

    positions = self.get_positions()
    velocities = self.get_velocities()

    position_i = positions[i]
    position_j = positions[j]

    velocity_i = velocities[i]
    velocity_j = velocities[j]

    mass_i = self.masses[i]
    mass_j = self.masses[j]

    radius_i = self.radii[i]
    radius_j = self.radii[j]

    difference = position_j - position_i
    distance = np.linalg.norm(difference)

    if distance < 1e-12:
        normal = np.array([1.0, 0.0, 0.0])
        distance = 1e-12
    else:
        normal = difference / distance

    minimum_distance = (
        radius_i + radius_j
    ) * config.COLLISION_DISTANCE_FACTOR

    overlap = minimum_distance - distance

    # Cisimlerin birbirinin içine girmesini önle.
    if overlap > 0:
        inverse_mass_i = 1.0 / mass_i
        inverse_mass_j = 1.0 / mass_j

        inverse_mass_sum = inverse_mass_i + inverse_mass_j

        correction = normal * (overlap * 0.8 / inverse_mass_sum)

        positions[i] -= correction * inverse_mass_i
        positions[j] += correction * inverse_mass_j

        self.set_positions(positions)

    # Bağıl hız
    relative_velocity = velocity_j - velocity_i
    velocity_along_normal = np.dot(relative_velocity, normal)

    # Cisimler birbirinden uzaklaşıyorsa yeni darbe uygulama.
    if velocity_along_normal >= 0:
        return

    restitution = config.COLLISION_RESTITUTION

    impulse_magnitude = (
        -(1.0 + restitution) * velocity_along_normal
        / (1.0 / mass_i + 1.0 / mass_j)
    )

    impulse = impulse_magnitude * normal

    velocities[i] -= impulse / mass_i
    velocities[j] += impulse / mass_j

    self.set_velocities(velocities)
    def reset(self):

        self.set_positions(
            self.initial_positions
        )

        self.set_velocities(
            self.initial_velocities
        )

        self.time = 0.0

        self.collision_detected = False
        self.collision_pair = None
