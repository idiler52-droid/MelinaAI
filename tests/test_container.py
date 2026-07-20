from melina.core.container import container

print("=" * 60)
print("CONTAINER TEST")
print("=" * 60)


class TestService:

    def hello(self):

        return "Merhaba Patron"


container.register(
    "test",
    TestService()
)

service = container.resolve("test")

print(service.hello())

print()

print(container.services)

print()

print("CONTAINER TEST BAŞARILI")