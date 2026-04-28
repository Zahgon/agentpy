"""
Agentpy Space Module
Content: Class for continuous spatial environments
"""

# TODO Add option of space without shape (infinite)
# TODO Custom iterator for neighbors() & select() for performance

import itertools
import numpy as np
import random as rd
import collections.abc as abc
from scipy import spatial
from .objects import SpatialEnvironment
from .tools import make_list, make_matrix
from .sequences import AgentList, AgentIter


class Space(SpatialEnvironment):
    """ Environment that contains agents with a continuous spatial topology.
    To add new space environments to a model, use :func:`Model.add_space`.
    For a discrete spatial topology, see :class:`Grid`.

    This class can be used as a parent class for custom space types.
    All agentpy model objects call the method :func:`setup` after creation,
    and can access class attributes like dictionary items.

    Arguments:
        model (Model): The model instance.
        shape (tuple of float): Size of the space.
            The length of the tuple defines the number of dimensions,
            and the values in the tuple define the length of each dimension.
        torus (bool, optional):
            Whether to connect borders (default False).
            If True, the space will be toroidal, meaning that agents who
            move over a border will re-appear on the opposite side.
            If False, they will remain at the edge of the border.
        **kwargs: Will be forwarded to :func:`Space.setup`.

    Attributes:
        agents (AgentIter):
            Iterator over all agents in the space.
        positions (dict of Agent):
            Dictionary linking each agent instance to its position.
        shape (tuple of float):
            Length of each spatial dimension.
        ndim (int):
            Number of dimensions.
        kdtree (scipy.spatial.cKDTree or None):
            KDTree of agent positions for neighbor lookup.
            Will be recalculated if agents have moved.
            If there are no agents, tree is None.
    """

    def __init__(self, model, shape, torus=False, **kwargs):

        super().__init__(model)

        self._torus = torus
        self._cKDTree = None
        self._sorted_agents = None
        self._sorted_agent_points = None

        self.positions = {}
        self.shape = tuple(shape)
        self.ndim = len(self.shape)

        self._set_var_ignore()
        self.setup(**kwargs)

    @property
    def agents(self):
        pass

    @property
    def kdtree(self):
        # Create new KDTree if necessary
        pass

    # Add and remove agents ------------------------------------------------- #

    def add_agents(self, agents, positions=None, random=False):
        """ Adds agents to the space environment.

        Arguments:
            agents (Sequence of Agent):
                Instance or iterable of agents to be added.
            positions (Sequence of positions, optional):
                The positions of the agents.
                Must have the same length as 'agents',
                with each entry being a position (array of float).
                If none is passed, all positions will be either be zero
                or random based on the argument 'random'.
            random (bool, optional):
                Whether to choose random positions (default False).
        """
        pass

    def remove_agents(self, agents):
        """ Removes agents from the space. """
        pass

    # Move and select agents ------------------------------------------------ #

    @staticmethod
    def _border_behavior(position, shape, torus):
        # Border behavior

        # Connected - Jump to other side
        pass

    def move_to(self, agent, pos):
        """ Moves agent to new position.

        Arguments:
            agent (Agent): Instance of the agent.
            pos (array_like): New position of the agent.
        """
        pass

    def move_by(self, agent, path):
        """ Moves agent to new position, relative to current position.

        Arguments:
            agent (Agent): Instance of the agent.
            path (array_like): Relative change of position.
        """
        pass

    def neighbors(self, agent, distance):
        """ Select agent neighbors within a given distance.
        Takes into account wether space is toroidal.

        Arguments:
            agent (Agent): Instance of the agent.
            distance (float):
                Radius around the agent in which to search for neighbors.

        Returns:
            AgentIter: Iterator over the selected neighbors.
        """
        pass

    def select(self, center, radius):
        """ Select agents within a given area.

        Arguments:
            center (array_like): Coordinates of the center of the search area.
            radius (float): Radius around the center in which to search.

        Returns:
            AgentIter: Iterator over the selected agents.
        """
        pass
