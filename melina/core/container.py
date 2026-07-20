"""
MelinaAI v4 Dependency Injection Container
"""

from __future__ import annotations

from typing import Any


class Container:
    """
    Global Dependency Injection Container.
    """

    def __init__(self) -> None:

        self._services: dict[str, Any] = {}

    def register(
        self,
        name: str,
        service: Any
    ) -> None:

        self._services[name] = service

    def resolve(
        self,
        name: str
    ) -> Any:

        if name not in self._services:
            raise KeyError(f"Service '{name}' bulunamadı.")

        return self._services[name]

    def exists(
        self,
        name: str
    ) -> bool:

        return name in self._services

    def clear(self) -> None:

        self._services.clear()

    @property
    def services(self) -> dict[str, Any]:

        return self._services


container = Container()