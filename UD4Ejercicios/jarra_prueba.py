from libreria import Jarra
import pytest

def test_constructor_jarra_vacia():
    # 1. Preparar
    contenido_esperado = 0
    # 2. Actuar
    jarra = Jarra(1000)
    contenido_real = jarra.contenido
    # 3. Comprobar
    assert contenido_real == contenido_esperado

def test_constructor_jarra_contenido_superior_a_capacidad():
    jarra = Jarra(1000,1500)
    contenido_real=jarra.contenido
    contenido_esperadp=1000
    assert contenido_real==contenido_esperadp
    
def test_jarra_llenar_desde():
    jarra = Jarra(1000, 200)
    otra= Jarra(2000, 1000)
    jarra.llenar_desde(otra)
    
    contenido_esperado_otra=200
    contenido_real_otra=otra.contenido
    
    
    contenido_esperado_jarra=1000
    contenido_real_jarra=jarra.contenido
    
    assert contenido_real_otra == contenido_esperado_otra and contenido_esperado_jarra==contenido_real_jarra


def test_jarra_capacidad_cero():
    with pytest.raises(ValueError):
        jarra = Jarra(0)

    
        
def test_jarra_capacidad_contenido_menor_cero():
    with pytest.raises(ValueError):
        jarra = Jarra(-1,-1)
        
        
def test_jarra_contenido_menor_cero():
    with pytest.raises(ValueError):
        jarra = Jarra(1,-1)
        
        
def test_exceder_capacidad():
    with pytest.raises(ValueError):
        jarra = Jarra(2,0)
        jarra.servir(3)
        
        


