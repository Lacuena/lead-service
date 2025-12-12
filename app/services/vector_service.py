def embed(text: str):
    # Ejemplo muy simple: usar longitud del texto como "vector"
    return [float(len(text))]


def similarity(a: list,b: list) -> float:
    # Similitud muy simple basada en longitud 

    if a[0] == 0 or b[0] == 0:
        return 0.0
    
    return 1 - abs(a[0] - b[0]) / max(a[0], b[0])