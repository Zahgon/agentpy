import agentpy as ap
import numpy as np


def gini(x):

    """ Calculate Gini Coefficient """
    pass


class WealthAgent(ap.Agent):

    """ An agent with wealth """

    def setup(self):

        pass

    def wealth_transfer(self):

        pass


class WealthModel(ap.Model):

    """
    Demonstration model of random wealth transfers.

    See Also:
        Notebook in the model library: :doc:`agentpy_wealth_transfer`

    Arguments:
        parameters (dict):

            - agents (int): Number of agents.
            - steps (int, optional): Number of time-steps.
    """

    def setup(self):
        pass

    def step(self):
        pass

    def update(self):
        pass

    def end(self):
        pass


class SegregationAgent(ap.Agent):

    def setup(self):
        """ Initiate agent attributes. """
        pass

    def update_happiness(self):
        """ Be happy if rate of similar neighbors is high enough. """
        pass

    def find_new_home(self):
        """ Move to random free spot and update free spots. """
        pass


class SegregationModel(ap.Model):
    """
    Demonstration model of segregation dynamics.

    See Also:
        Notebook in the model library: :doc:`agentpy_segregation`

    Arguments:
        parameters (dict):

            - want_similar (float):
              Percentage of similar neighbors
              for agents to be happy
            - n_groups (int): Number of groups
            - density (float): Density of population
            - size (int): Height and length of the grid
            - steps (int, optional): Maximum number of steps
    """

    def setup(self):

        # Parameters
        pass

    def update(self):
        # Update list of unhappy people
        pass

    def step(self):
        # Move unhappy people to new location
        pass

    def get_segregation(self):
        # Calculate average percentage of similar neighbors
        pass

    def end(self):
        # Measure segregation at the end of the simulation
        pass
