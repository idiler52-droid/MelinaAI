from melina.core.router import router

print("=" * 60)
print("ROUTER TEST")
print("=" * 60)


def hello():

    return "Merhaba Patron"


router.register(
    "hello",
    hello
)

print()

print(router.exists("hello"))

print()

print(router.dispatch("hello"))

print()

print(router.routes)

print()

print("ROUTER TEST BAŞARILI")