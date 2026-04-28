"""
Agentpy Tools Module
Content: Errors, generators, and base classes
"""

from numpy import ndarray
from collections.abc import Sequence

class AgentpyError(Exception):
    pass


def make_none(*args, **kwargs):
    pass


class InfoStr(str):
    """ String that is displayed in user-friendly format. """
    def __repr__(self):
        return self


def make_matrix(shape, loc_type=make_none, list_type=list, pos=None):
    """ Returns a nested list with given shape and class instance. """
    pass


def make_list(element, keep_none=False):
    """ Turns element into a list of itself
    if it is not of type list or tuple. """
    pass


def param_tuples_to_salib(param_ranges_tuples):
    """ Convert param_ranges to SALib Format """
    pass


class AttrDict(dict):
    """ Dictionary where attribute calls are handled like item calls.

    Examples:

        >>> ad = ap.AttrDict()
        >>> ad['a'] = 1
        >>> ad.a
        1

        >>> ad.b = 2
        >>> ad['b']
        2
    """

    def __init__(self, *args, **kwargs):
        if args == (None, ):
            args = ()  # Empty tuple
        super().__init__(*args, **kwargs)

    def __getattr__(self, name):
        try:
            return self.__getitem__(name)
        except KeyError:
            # Important for pickle to work
            raise AttributeError(name)

    def __setattr__(self, name, value):
        self.__setitem__(name, value)

    def __delattr__(self, item):
        del self[item]

    def _short_repr(self):
        pass


class ListDict(Sequence):
    """ List with fast deletion & lookup. """
    # H/T Amber https://stackoverflow.com/a/15993515/14396787

    def __init__(self, iterable):
        self.item_to_position = {}
        self.items = []
        for item in iterable:
            self.append(item)

    def __iter__(self):
        return iter(self.items)

    def __len__(self):
        return len(self.items)

    def __getitem__(self, item):
        return self.items[item]

    def __contains__(self, item):
        return item in self.item_to_position

    def extend(self, seq):
        pass

    def append(self, item):
        pass

    def replace(self, old_item, new_item):
        pass

    def remove(self, item):
        pass

    def pop(self, index):
        """ Remove an object from the group by index. """
        pass
