
import numpy as np

# ==========================================
# PHYSICS
# ==========================================

GRAVITATIONAL_CONSTANT = 1.0

SOFTENING = 0.04

TIME_STEP = 0.002

SIMULATION_SPEED = 1.0

INTEGRATOR = "leapfrog"

RELATIVE_TOLERANCE = 1e-9
ABSOLUTE_TOLERANCE = 1e-11

# Physical collision detection
ENABLE_COLLISION = False

COLLISION_PAUSE = False

COLLISION_DISTANCE_FACTOR = 1.0
COLLISION_RESTITUTION = 0.85
# ==========================================
# WINDOW
# ==========================================

WINDOW_WIDTH = 1400
WINDOW_HEIGHT = 900

WINDOW_TITLE = "Three Body Problem Simulator"

FPS = 60

BACKGROUND_COLOR = (0.005, 0.008, 0.02, 1.0)

# ==========================================
# CAMERA
# ==========================================

CAMERA_DISTANCE = 22.0

CAMERA_MIN_DISTANCE = 3.0
CAMERA_MAX_DISTANCE = 100.0

CAMERA_ROTATION_SPEED = 0.4
CAMERA_ZOOM_SPEED = 1.0

# ==========================================
# VISUALIZATION
# ==========================================

SHOW_TRAILS = True
TRAIL_LENGTH = 2000

SHOW_AXES = False
SHOW_GRID = False

SHOW_STARS = True

STAR_COUNT = 1200

SHOW_GLOW = True

BODY_SEGMENTS = 48

TRAIL_WIDTH = 2.5

# ==========================================
# INITIAL CONDITIONS
# ==========================================

INITIAL_BODIES = [
    {
        "name": "Body 1",
        "mass": 0.999,
        "position": [-0.97000436, 0.24308753, 0.0],
        "velocity": [0.466203685, 0.43236573, 0.0],
        "radius": 0.13,
        "color": (1.0, 0.25, 0.18)
    },
    {
        "name": "Body 2",
        "mass": 0.990,
        "position": [0.97000436, -0.24308753, 0.0],
        "velocity": [0.466203685, 0.43236573, 0.0],
        "radius": 0.12,
        "color": (0.2, 0.55, 1.0)
    },
    {
        "name": "Body 3",
        "mass": 0.995,
        "position": [0.0, 0.0, 0.0],
        "velocity": [-0.93240737, -0.86473146, 0.0],
        "radius": 0.14,
        "color": (1.0, 0.75, 0.2)
    }
]	