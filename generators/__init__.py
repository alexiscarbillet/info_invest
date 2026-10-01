"""
Consolidated generator modules for info_invest.
Each generator module handles a specific topic.
"""

from .ai import generate_ai
from .architecture import generate_architecture
from .cloud import generate_cloud
from .cncf import generate_cncf
from .electricity import generate_electricity
from .hardware import generate_hardware
from .network import generate_network
from .pokemon import generate_pokemon
from .sql import generate_sql
from .bash import generate_bash
from .python import generate_python
from .linux import generate_linux
from .canada_news import generate_canada_news
from .canada_law_news import generate_canada_law_news
from .cve_alerts import generate_cve_alerts

__all__ = [
    "generate_ai",
    "generate_architecture",
    "generate_cloud",
    "generate_cncf",
    "generate_electricity",
    "generate_hardware",
    "generate_network",
    "generate_pokemon",
    "generate_sql",
    "generate_bash",
    "generate_python",
    "generate_linux",
    "generate_canada_news",
    "generate_canada_law_news",
    "generate_cve_alerts",
]

