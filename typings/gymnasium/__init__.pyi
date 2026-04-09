"""Local typing patch for gymnasium dynamic exports used in this workspace."""

from . import envs as envs
from gymnasium.core import ActionWrapper as ActionWrapper
from gymnasium.core import Env as Env
from gymnasium.core import ObservationWrapper as ObservationWrapper
from gymnasium.core import RewardWrapper as RewardWrapper
from gymnasium.core import Wrapper as Wrapper
from gymnasium.envs.registration import make as make
from gymnasium.envs.registration import register as register
from gymnasium.envs.registration import spec as spec
from gymnasium.spaces import Space as Space

__version__: str

__all__ = ["Env", "Space", "Wrapper", "make", "spec", "register", "envs"]
