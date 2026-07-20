"""
MelinaAI v4 Custom Exceptions
"""


class MelinaError(Exception):
    """Melina için temel hata sınıfı."""


class ConfigurationError(MelinaError):
    """Yapılandırma hataları."""


class ServiceError(MelinaError):
    """Servis hataları."""


class MemoryError(MelinaError):
    """Hafıza sistemi hataları."""


class PluginError(MelinaError):
    """Plugin sistemi hataları."""


class RouterError(MelinaError):
    """Router hataları."""


class AIError(MelinaError):
    """Yapay zekâ hataları."""