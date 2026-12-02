from horoscope.domain.model.horoscope_reading import HoroscopeReading


def format_horoscope(reading: HoroscopeReading) -> str:
    return (
        f"🔮 <b>Horóscopo de {reading.sign}</b>\n\n"
        f"{reading.horoscope}\n\n"
        f"🎭 Mood: {reading.mood}\n"
        f"🎨 Color de la suerte: {reading.color}\n"
        f"🔢 Número de la suerte: {reading.lucky_number}\n"
        f"⏰ Hora de la suerte: {reading.lucky_time}\n"
        f"💞 Compatible hoy con: {reading.compatibility}"
    )
