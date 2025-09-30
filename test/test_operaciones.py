import pytest
import operaciones


def test_sumar():
    assert operaciones.sumar(2,4) == 6




def test_division_por_cero():       ##raises funciona para devolverme expresiones de errores ej KeyError
    with pytest.raises(ValueError):
        operaciones.dividir(10,0)


## @ es un decorador es para probar cosas dentro de mi codigo sin modificarlo.
@pytest.mark.parametrize("a,b, esperado", [
    (2,5,7), #numeros positivos
    (-4, -2, -6), #numeros negativos
    (0,0,0) #numeros ceros
])
def test_sumar_varios(a,b, esperado):
    assert operaciones.sumar(a,b) == esperado


def test_restar_con_fixture (numeros):
    a,b = numeros
    assert operaciones.restar(a,b) == 0

def test_sumar_con_fixture (numeros):
    a,b = numeros
    assert operaciones.sumar (a,b) == 10


def test_estructura_dicc():
    data = {'nombre':'Luisa', 'edad': 34 }

    assert 'nombre' in data   #comprueba que la clave nombre este en el dic
    assert 'edad' in data

    #Comprueba que el valor del nombre sea un string. aca devuelve el valor de la clave , no la clave 
    assert isinstance (data ['nombre'], str) 
    assert isinstance (data ['edad'], int) 

def test_estructura_list():
    items = [{'id': 1,'id': 2 }]   

    assert all ('id' in item for item in items)