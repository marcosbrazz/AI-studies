# 📘 Aula 10 — Computação Científica em Python

## 🧠 Introdução
- Python possui um forte ecossistema para **computação científica**
- Alternativa ao MATLAB
- Baseado em bibliotecas open source  

---

## 📦 Ecossistema SciPy
- Principais bibliotecas:
  - **NumPy** → cálculo numérico
  - **Pandas** → análise de dados
  - **Matplotlib** → visualização  

---

# 🔢 NumPy

## 🌟 Visão Geral
- Biblioteca central para computação científica  
- Suporte a **tensores n-dimensionais**  

---

## 🧱 numpy.array

### Características
- Homogêneo (mesmo tipo)
- Multidimensional
- Denso
- Prismático  

---

## ⚙️ Criação de Arrays

### A partir de listas
```python
import numpy as np

a = np.array([1, 2, 3])
b = np.array([[1, 2], [3, 4]])

print(a)
# [1 2 3]

print(b)
# [[1 2]
#  [3 4]]
```

### Com ranges
```python
np.arange(0, 10, 2)
# [0 2 4 6 8]

np.linspace(0, 1, 5)
# [0.   0.25 0.5  0.75 1.  ]
```

### Inicialização
```python
np.zeros((2, 3))
# [[0. 0. 0.]
#  [0. 0. 0.]]

np.ones((2, 3))
# [[1. 1. 1.]
#  [1. 1. 1.]]

np.full((2, 3), 7)
# [[7 7 7]
#  [7 7 7]]

np.empty((2, 3))
# valores indefinidos (lixo de memória)
```

### Baseado em função
```python
np.fromfunction(lambda i, j: i + j, (3, 3))
# [[0. 1. 2.]
#  [1. 2. 3.]
#  [2. 3. 4.]]
```

---

## 💾 Persistência
```python
np.save("array.npy", a)
np.load("array.npy")
# [1 2 3]

np.savetxt("array.txt", a)
np.loadtxt("array.txt")
# [1. 2. 3.]
```

---

## 📊 Atributos
```python
a = np.array([1, 2, 3])

a.shape
# (3,)

a.ndim
# 1

a.size
# 3

a.dtype
# dtype('int64')
```

---

## 🔍 Indexação e Fatiamento

```python
a = np.array([[1, 2, 3], [4, 5, 6]])

a[0, 1]
# 2

a[:, 1]
# [2 5]

a[0:2, 1:]
# [[2 3]
#  [5 6]]

a[::2]
# [[1 2 3]]
```

### Nova dimensão
```python
a = np.array([1, 2, 3])
a[:, np.newaxis]
# [[1]
#  [2]
#  [3]]
```

---

## 🔁 Iteração e Transformações
```python
a = np.array([[1, 2], [3, 4]])

for linha in a:
    print(linha)
# [1 2]
# [3 4]

for x in a.flat:
    print(x)
# 1
# 2
# 3
# 4

a.reshape((4, 1))
# [[1]
#  [2]
#  [3]
#  [4]]

a.transpose()
# [[1 3]
#  [2 4]]
```

---

## 🔗 Combinação de Arrays
```python
a = np.array([1, 1])
b = np.array([2, 2])

np.stack((a, b))
# [[1 1]
#  [2 2]]

np.concatenate((a, b))
# [1 1 2 2]
```

---

## ➕ Operações Básicas

### Elemento a elemento
```python
a = np.array([1, 2, 3])
b = np.array([1, 2, 3])

a * b
# [1 4 9]
```

### Broadcasting
```python
a = np.array([[1, 1], [2, 2], [3, 3]])
b = np.array([1, 0])

a * b
# [[1 0]
#  [2 0]
#  [3 0]]
```

---

## 🧮 Funções Matemáticas
```python
np.sqrt(np.array([1, 4, 9]))
# [1. 2. 3.]

func = np.vectorize(lambda x, y: x if x > y else y)
func([1, 2, 3], [3, 2, 1])
# [3 2 3]
```

---

## 📐 Álgebra Linear

### Produto
```python
a = np.array([1, 2, 3])
b = np.array([[1, 1], [2, 2], [3, 3]])

a.dot(b)
# [14 14]
```

### Operações avançadas
```python
matriz = np.array([[1, 2], [3, 4]])

np.linalg.inv(matriz)
# [[-2.   1. ]
#  [ 1.5 -0.5]]

np.linalg.solve(matriz, np.array([5, 6]))
# [-4.   4.5]

np.linalg.eig(matriz)
# (array([-0.372...,  5.372...]),
#  array([[-0.824..., -0.416...],
#         [ 0.566..., -0.909...]]))
```

---

## 📉 Redução
```python
a = np.array([[1, 2], [3, 4]])

a.sum()
# 10

a.mean()
# 2.5

a.min()
# 1

a.max()
# 4

np.ones((3,2,4)).sum(axis=(0,1))
# [6. 6. 6. 6.]
```

---

# 📊 Matplotlib

```python
import matplotlib.pyplot as plt

x = [1, 2, 3]
y = [2, 4, 6]

plt.plot(x, y)
plt.title("Exemplo de Gráfico")
plt.show()
# Exibe um gráfico de linha crescente
```

---

# ✅ Resumo Final
- NumPy → base da computação científica  
- Arrays multidimensionais eficientes  
- Conceitos-chave:
  - Indexação e slicing
  - Broadcasting
  - Álgebra linear  
- Matplotlib → visualização  