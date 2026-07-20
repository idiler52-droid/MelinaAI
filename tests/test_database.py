from melina.memory.database import database

print("=" * 60)
print("DATABASE TEST")
print("=" * 60)

database.execute(
    "INSERT OR REPLACE INTO memory(key,value) VALUES(?,?)",
    ("isim", "İsmail")
)

row = database.fetchone(

    "SELECT value FROM memory WHERE key=?",

    ("isim",)

)

print()

print(row)

print()

print("DATABASE TEST BAŞARILI")