# core/swimmer.py
"""
Swimmer class definition for microswimmer simulation.
Each swimmer is modeled as a Taylor line with assigned properties.
"""

import numpy as np
from config import params


class Swimmer:
    def __init__(self, swimmer_id, swimmer_type="A"):
        """
        Initialize a swimmer.

        Args:
            swimmer_id (int): unique identifier
            swimmer_type (str): "A" for fast, "B" for slow
        """
        self.id = swimmer_id
        self.type = swimmer_type

        # Assign frequency based on type
        if swimmer_type == "A":
            self.frequency = params.FREQ_A
            self.color = "green"
        else:
            self.frequency = params.FREQ_B
            self.color = "red"

        # Physical properties
        self.amplitude = params.AMPLITUDE
        self.length = params.LENGTH

        # Position & velocity placeholders
        self.position = self._init_position()
        self.velocity = np.zeros(2)  # 2D velocity vector

        # Store trajectory for visualization
        self.trajectory = []

    def _init_position(self):
        """Initialize position randomly inside the boundary."""
        if params.BOUNDARY_TYPE == "circular":
            r = np.sqrt(np.random.rand()) * params.RADIUS
            theta = 2 * np.pi * np.random.rand()
            return np.array([r * np.cos(theta), r * np.sin(theta)])
        else:
            # Square or periodic
            return np.random.uniform(-params.BOX_SIZE/2,
                                     params.BOX_SIZE/2,
                                     size=2)

    def update(self, dt):
        """
        Update swimmer position and velocity.
        (Placeholder - actual hydrodynamics/interaction logic will go here.)
        """
        # TODO: Implement motion equations
        # For now, just store trajectory
        self.trajectory.append(self.position.copy())

    def __repr__(self):
        return f"<Swimmer {self.id} type={self.type} freq={self.frequency:.5f}>"
