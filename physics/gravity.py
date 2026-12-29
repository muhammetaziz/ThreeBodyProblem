
import numpy as np


def calculate_accelerations(
    positions,
    masses,
    gravitational_constant=1.0,
    softening=0.05
):
    positions = np.asarray(
        positions,
        dtype=np.float64
    )

    masses = np.asarray(
        masses,
        dtype=np.float64
    )

    count = len(masses)

    if positions.shape != (count, 3):
        raise ValueError("Invalid position dimensions.")

    if np.any(masses <= 0):
        raise ValueError("Masses must be positive.")

    accelerations = np.zeros_like(positions)

    # Pairwise displacement:
    # displacement[i, j] = position[j] - position[i]

    displacement = (
        positions[np.newaxis, :, :]
        - positions[:, np.newaxis, :]
    )

    distance_squared = np.sum(
        displacement ** 2,
        axis=2
    ) + softening ** 2

    np.fill_diagonal(
        distance_squared,
        np.inf
    )

    inverse_distance_cubed = (
        distance_squared ** -1.5
    )

    acceleration_contributions = (
        gravitational_constant
        * masses[np.newaxis, :, np.newaxis]
        * displacement
        * inverse_distance_cubed[:, :, np.newaxis]
    )

    accelerations = np.sum(
        acceleration_contributions,
        axis=1
    )

    return accelerations


def calculate_pairwise_distances(positions):

    positions = np.asarray(
        positions,
        dtype=np.float64
    )

    displacement = (
        positions[:, np.newaxis, :]
        - positions[np.newaxis, :, :]
    )

    distances = np.linalg.norm(
        displacement,
        axis=2
    )

    return distances
