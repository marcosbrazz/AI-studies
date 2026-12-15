# Importe TypeVar aqui e declare a variável de tipo
from typing import TypeVar
# Modifique a linha abaixo
T = TypeVar("T")
def func(a: list[T], i: int) -> T:
  return a[i]
