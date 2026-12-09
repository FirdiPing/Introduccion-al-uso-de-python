import pytest

from libreria import *

def test_sumatorio_de_3():
    resultado_esperado=6
    resultado_obtenido=sumatorio(3)
    
    assert resultado_obtenido==resultado_esperado

def test_sumatorio_error_menor_que_cero():
    with pytest.raises(ValueError):
        sumatorio(-1)
        
        
def test_sumatorio_error_tipo():
    with pytest.raises(TypeError):
        sumatorio("hola")
        

