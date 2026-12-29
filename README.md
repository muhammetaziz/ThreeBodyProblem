# Three Body Problem Simulator

A 3D gravitational simulation of the classical **Three-Body Problem**, developed with Python, NumPy, SciPy, Pygame and OpenGL.

The project simulates the gravitational interactions between three bodies using Newtonian mechanics and provides multiple numerical integration methods to explore their orbital dynamics, stability and energy conservation.

## Overview

The Three-Body Problem describes the motion of three objects interacting through mutual gravitational attraction. Unlike the two-body problem, there is no general closed-form analytical solution for arbitrary initial conditions.

This project provides a real-time 3D environment to visualize and explore this complex dynamical system.

### Key Features

- **3D Gravitational Simulation:** Models the mutual gravitational interactions of three bodies using Newton's law of universal gravitation.
- **Multiple Numerical Integrators:** Supports RK4, Leapfrog and DOP853 numerical integration methods.
- **Figure-Eight Orbit:** Includes initial conditions based on the classical three-body figure-eight solution.
- **Collision Handling:** Detects collisions and calculates collision responses using momentum-based impulse resolution.
- **Energy and Momentum Monitoring:** Tracks kinetic energy, potential energy, total energy, linear momentum and angular momentum.
- **Real-Time Visualization:** Renders bodies, orbital trails, stars and glow effects using OpenGL.
- **Interactive Camera:** Supports camera rotation and zoom controls.
- **Simulation Speed Control:** Adjusts simulation speed during execution.

## Numerical Integration Methods

The simulator supports three numerical integration methods:

| Method | Description |
|---|---|
| RK4 | Fourth-order Runge-Kutta method with four derivative evaluations per step. |
| Leapfrog | Symplectic integration method designed for long-term orbital simulations. |
| DOP853 | High-order adaptive numerical integration method provided by SciPy. |

These methods solve the same gravitational equations using different numerical approaches.

Comparing them helps investigate numerical accuracy, computational cost and long-term energy behavior.

## Physics Model

The gravitational acceleration of body \(i\) due to the other bodies is calculated using:

\[
\mathbf{a}_i =
G \sum_{j \neq i}
m_j
\frac{\mathbf{r}_j-\mathbf{r}_i}
{|\mathbf{r}_j-\mathbf{r}_i|^3}
\]

Where:

- \(G\): Gravitational constant
- \(m_j\): Mass of another body
- \(\mathbf{r}_i\): Position of body \(i\)
- \(\mathbf{r}_j\): Position of body \(j\)

The simulation also calculates:

- Kinetic Energy
- Gravitational Potential Energy
- Total Mechanical Energy
- Linear Momentum
- Angular Momentum
- Center of Mass

The project uses normalized simulation units rather than SI units.

## Technologies

- Python 3.12
- NumPy
- SciPy
- Pygame / pygame-ce
- PyOpenGL
- OpenGL

## Project Structure

```text
ThreeBodySimulator/
│
├── main.py
├── config.py
│
├── physics/
│   ├── __init__.py
│   ├── body.py
│   ├── gravity.py
│   ├── integrator.py
│   └── system.py
│
├── simulation/
│   └── engine.py
│
├── visualization/
│   ├── renderer.py
│   └── controls.py
│
└── utils/
    └── metrics.py
```

### Module Responsibilities

| Module | Responsibility |
|---|---|
| `physics/body.py` | Defines the physical properties of each body. |
| `physics/gravity.py` | Calculates gravitational accelerations and distances. |
| `physics/integrator.py` | Implements numerical integration algorithms. |
| `physics/system.py` | Manages the three-body system and collision detection. |
| `simulation/engine.py` | Controls simulation execution, timing and speed. |
| `visualization/renderer.py` | Handles 3D rendering and visual effects. |
| `visualization/controls.py` | Handles keyboard, mouse and camera interactions. |
| `utils/metrics.py` | Calculates physical quantities and conservation errors. |
| `config.py` | Contains simulation and visualization settings. |

## Installation

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/ThreeBodySimulator.git
cd ThreeBodySimulator
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

Activate it on Windows:

```powershell
.\venv\Scripts\Activate.ps1
```

### 3. Install Dependencies

```bash
pip install numpy scipy pygame-ce PyOpenGL PyOpenGL-accelerate
```

### 4. Run the Simulation

```bash
python main.py
```

A compatible OpenGL environment is required.

## Controls

| Key / Input | Action |
|---|---|
| `SPACE` | Pause / Resume simulation |
| `R` | Reset simulation |
| `1` | Select RK4 |
| `2` | Select Leapfrog |
| `3` | Select DOP853 |
| `V` | Change simulation speed |
| `T` | Toggle orbital trails |
| `G` | Toggle glow effects |
| Mouse Drag | Rotate camera |
| Mouse Wheel | Zoom in / out |
| `ESC` | Exit |

### Simulation Speed Levels

Press `V` to cycle through:

```text
0.25x → 0.5x → 1x → 2x → 4x → 8x → 16x → 32x
```

## Configuration

Simulation parameters can be modified in `config.py`.

Examples include:

- Gravitational constant
- Integration time step
- Initial body masses
- Initial positions and velocities
- Body radii and colors
- Collision settings
- Camera distance
- Trail length
- Rendering options

This allows different initial conditions and orbital behaviors to be explored without modifying the core simulation logic.

## Collision Model

The simulator detects collisions based on the physical radii of the bodies.

When a collision occurs, a momentum-based impulse response is calculated using a coefficient of restitution.

This allows bodies to react to collisions and continue moving instead of automatically stopping the simulation.

Collision response is a simplified physical model and does not include deformation, fragmentation or gravitationally bound merger modeling.

## Notes and Limitations

- The system uses normalized units, not real-world astronomical units.
- Three-body dynamics can be highly sensitive to initial conditions.
- Numerical integration introduces approximation errors.
- Leapfrog is particularly useful for long-term orbital simulations with a fixed time step.
- DOP853 uses adaptive step sizes internally.
- Collision handling is simplified and is not intended to model realistic astrophysical collisions.
- The figure-eight initial conditions represent a special periodic solution; arbitrary initial conditions can produce very different trajectories.

## Future Improvements

Potential future developments include:

- More configurable initial orbital conditions.
- Additional numerical integration algorithms.
- Improved collision and merger models.
- Enhanced energy conservation visualization.
- Simulation data export.
- 3D trajectory analysis and comparison tools.

## Purpose

This project was developed to explore classical gravitational dynamics, numerical integration methods and real-time 3D scientific visualization.

It combines concepts from classical mechanics, numerical analysis and software development in an interactive simulation environment.

---

**Developed with Python, NumPy, SciPy, Pygame and OpenGL.**
