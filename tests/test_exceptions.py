from melina.core.exceptions import (
    AIError,
    ConfigurationError,
    MemoryError,
    MelinaError,
    PluginError,
    RouterError,
    ServiceError,
)

print("=" * 60)
print("EXCEPTIONS TEST")
print("=" * 60)

errors = [
    MelinaError,
    ConfigurationError,
    ServiceError,
    MemoryError,
    PluginError,
    RouterError,
    AIError,
]

for error in errors:
    print(f"✓ {error.__name__}")

print()
print("EXCEPTIONS TEST BAŞARILI")