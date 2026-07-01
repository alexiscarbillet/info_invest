"""
Consolidated generator modules for info_invest.
Each generator module handles a specific topic.
"""

from .ai import generate_ai
from .architecture import generate_architecture
from .cloud import generate_cloud
from .cncf import generate_cncf
from .crypto import generate_crypto
from .cve import generate_cve
from .electricity import generate_electricity
from .hardware import generate_hardware
from .network import generate_network
from .pokemon import generate_pokemon
from .newsletter import generate_newsletter

__all__ = [
    "generate_ai",
    "generate_architecture",
    "generate_cloud",
    "generate_cncf",
    "generate_crypto",
    "generate_cve",
    "generate_electricity",
    "generate_hardware",
    "generate_network",
    "generate_pokemon",
    "generate_newsletter",
]
