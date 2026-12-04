def calcular_media(notas: list[float]) -> float:
    if len(notas) == 0:
        return 0.0
    media = sum(notas) / len(notas)
    return round(media, 1)

