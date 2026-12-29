
import numpy as np

import config


class SimulationMetrics:

    def __init__(self, system):

        self.system = system

        self.initial_energy = None
        self.initial_momentum = None
        self.initial_angular_momentum = None

        self.reset_reference()

    def kinetic_energy(self):

        velocities = self.system.get_velocities()

        masses = self.system.masses

        return float(
            0.5 * np.sum(
                masses[:, None] * velocities ** 2
            )
        )

    def potential_energy(self):

        positions = self.system.get_positions()

        masses = self.system.masses

        energy = 0.0

        for i in range(3):

            for j in range(i + 1, 3):

                displacement = (
                    positions[j] - positions[i]
                )

                distance = np.sqrt(
                    np.dot(displacement, displacement)
                    + config.SOFTENING ** 2
                )

                energy -= (
                    config.GRAVITATIONAL_CONSTANT
                    * masses[i]
                    * masses[j]
                    / distance
                )

        return float(energy)

    def total_energy(self):

        return (
            self.kinetic_energy()
            + self.potential_energy()
        )

    def total_momentum(self):

        velocities = self.system.get_velocities()

        return np.sum(
            self.system.masses[:, None] * velocities,
            axis=0
        )

    def total_angular_momentum(self):

        positions = self.system.get_positions()

        velocities = self.system.get_velocities()

        masses = self.system.masses

        angular_momentum = np.zeros(3)

        for i in range(3):

            angular_momentum += (
                masses[i]
                * np.cross(
                    positions[i],
                    velocities[i]
                )
            )

        return angular_momentum

    def center_of_mass(self):

        return self.system.center_of_mass()

    def pairwise_distances(self):

        return self.system.pairwise_distances()

    @staticmethod
    def relative_error(current, initial):

        current = np.asarray(current, dtype=np.float64)
        initial = np.asarray(initial, dtype=np.float64)

        denominator = np.linalg.norm(initial)

        difference = np.linalg.norm(
            current - initial
        )

        if denominator < 1e-15:

            return float(difference)

        return float(
            difference / denominator * 100.0
        )

    def energy_error(self):

        return self.relative_error(
            self.total_energy(),
            self.initial_energy
        )

    def momentum_error(self):

        return self.relative_error(
            self.total_momentum(),
            self.initial_momentum
        )

    def angular_momentum_error(self):

        return self.relative_error(
            self.total_angular_momentum(),
            self.initial_angular_momentum
        )

    def reset_reference(self):

        self.initial_energy = self.total_energy()

        self.initial_momentum = (
            self.total_momentum().copy()
        )

        self.initial_angular_momentum = (
            self.total_angular_momentum().copy()
        )

    def snapshot(self):

        distances = self.pairwise_distances()

        return {
            "time": self.system.time,

            "kinetic_energy": self.kinetic_energy(),

            "potential_energy": self.potential_energy(),

            "total_energy": self.total_energy(),

            "momentum": self.total_momentum(),

            "angular_momentum": self.total_angular_momentum(),

            "center_of_mass": self.center_of_mass(),

            "distances": distances,

            "minimum_distance": self.system.minimum_distance(),

            "energy_error_percent": self.energy_error(),

            "momentum_error_percent": self.momentum_error(),

            "angular_momentum_error_percent":
                self.angular_momentum_error()
        }
