# src/simulation.py
"""
Main simulation engine for microswimmers.
Handles initialization, time evolution, and saving state for visualization.
"""

import numpy as np
from config import params
from src.swimmer import Swimmer


class Simulation:
    def __init__(self):
        np.random.seed(params.SEED)

        # Initialize swimmer population
        self.swimmers = []
        for i in range(params.NUM_SWIMMERS):
            swimmer_type = "A" if i % 2 == 0 else "B"  # half A, half B
            self.swimmers.append(Swimmer(i, swimmer_type))

        # Time settings
        self.dt = params.dt
        self.total_steps = int(params.TOTAL_TIME / self.dt)

        # For storing snapshots
        self.snapshots = []

    def step(self, t):
        """Perform one simulation step at time t."""
        for swimmer in self.swimmers:
            swimmer.update(self.dt)

        # Save snapshot every nth step
        if t % params.SAVE_EVERY == 0:
            snapshot = [(s.position.copy(), s.color) for s in self.swimmers]
            self.snapshots.append(snapshot)

    def run(self):
        """Run the full simulation."""
        print(f"Running simulation with {len(self.swimmers)} swimmers...")
        for step in range(self.total_steps):
            self.step(step)
        print("Simulation complete!")

    def get_snapshots(self):
        """Return all saved snapshots."""
        return self.snapshots
