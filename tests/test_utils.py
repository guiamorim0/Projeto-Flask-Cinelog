from app.utils import calcular_media

def test_varias_notas_media():
    notas = [5, 4, 3]
    result = calcular_media(notas)

    assert result == 4.0

def test_uma_nota_media():
    notas = [5]
    result = calcular_media(notas)

    assert result == 5.0

def test_lista_vazia():
    notas = []
    result = calcular_media(notas)

    assert result == 0.0

def test_bonus_media():
    notas = [4, 4, 5]
    result =  calcular_media(notas)

    assert result == 4.3    