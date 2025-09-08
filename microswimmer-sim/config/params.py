 # config/params.py
"""
Simulation parameters for microswimmer project.
Modify these values to control the simulation behavior and video output.
"""

# -----------------------------
# General simulation parameters
# -----------------------------
NUM_SWIMMERS = 150          # total number of swimmers
dt= 0.01                  # time step dt=0.01Dt
TOTAL_TIME = 100           # total simulation time
SAVE_EVERY = 10            # save every nth frame for video

# -----------------------------
# Swimmer properties
# -----------------------------
AMPLITUDE = 0.15           # amplitude of swimmer beat (in units of a)
LENGTH = 100                # contour length of swimmer (number of beads)
FREQ_A = 0.00525               # frequency of type A swimmer
FREQ_B = 0.00475           # frequency of type B swimmer
avgFreq=(FREQ_A+FREQ_B ) /2
DELTA_NU = (FREQ_A - FREQ_B)/avgFreq # frequency difference

# -----------------------------
# Environment properties
# -----------------------------
BOUNDARY_TYPE = "circular" # options: "circular", "square", "periodic"
RADIUS = 100               # radius for circular confinement
BOX_SIZE = 200             # size for square/periodic boundaries

# -----------------------------
# Visualization parameters
# -----------------------------
FIGSIZE = (6, 6)           # size of matplotlib figure
FPS = 10                   # frames per second for video
OUTPUT_FILE = "data/videos/simulation.mp4"  # output video file path

# -----------------------------
# Random seed (for reproducibility)
# -----------------------------
SEED = 42
