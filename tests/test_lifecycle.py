from melina.core.lifecycle import lifecycle

print("=" * 60)
print("LIFECYCLE TEST")
print("=" * 60)

print()

lifecycle.startup()

print()

print("Started :", lifecycle.started)

print()

lifecycle.shutdown()

print()

print("Started :", lifecycle.started)

print()

print("LIFECYCLE TEST BAŞARILI")