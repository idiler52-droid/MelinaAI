from melina.core.logger import logger

print("=" * 60)
print("LOGGER TEST")
print("=" * 60)

logger.info("Melina başlatıldı.")

logger.warning("Bu bir test uyarısı.")

logger.error("Bu bir test hatası.")

logger.debug("Debug mesajı.")

logger.critical("Kritik hata.")

print()
print("LOGGER TEST BAŞARILI")