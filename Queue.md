En Python puedes usar la clase **`Queue`** del módulo estándar **`queue`** (sí, con minúscula). Este módulo está diseñado para manejar colas seguras entre hilos (thread-safe), pero también puedes usarlo para propósitos generales.

Aquí te explico cómo importarla y hacer operaciones básicas como **enqueue (poner)** y **dequeue (sacar)** 👇

---

### 🧩 Importar y crear una cola

```python
from queue import Queue

# Crear una cola vacía
q = Queue()
```

---

### ➕ Enqueue (agregar un elemento)

```python
q.put("A")
q.put("B")
q.put("C")
```

---

### ➖ Dequeue (sacar un elemento)

```python
item = q.get()
print(item)  # Imprime 'A'
```

`get()` saca el **primer elemento ingresado** (FIFO: *First In, First Out*).

---

### 📏 Otras operaciones útiles

```python
# Saber si la cola está vacía
q.empty()   # True o False

# Saber cuántos elementos hay
q.qsize()

# Ver (pero no sacar) el siguiente elemento (no hay método directo, pero puedes usar una lista)
```

> ⚠️ `Queue` no tiene un método `peek()` para ver el próximo elemento sin sacarlo.
> Si quieres eso, puedes usar una lista o `collections.deque`.

---

### 🌀 Alternativa con `collections.deque`

Si no necesitas sincronización entre hilos (solo una estructura FIFO simple), es más rápido y común usar `deque`:

```python
from collections import deque

# Crear la cola
q = deque()

# Enqueue
q.append("A")
q.append("B")

# Dequeue
item = q.popleft()  # Saca el primero
print(item)  # 'A'

# Ver el siguiente sin sacarlo
print(q[0])  # 'B'
```

---

### ✅ Resumen

| Operación   | `queue.Queue` | `collections.deque` |
| ----------- | ------------- | ------------------- |
| Enqueue     | `q.put(x)`    | `q.append(x)`       |
| Dequeue     | `q.get()`     | `q.popleft()`       |
| Peek        | ❌ No tiene    | ✅ `q[0]`            |
| Thread-safe | ✅ Sí          | ❌ No                |

---

¿Quieres que te muestre un ejemplo corto de cómo usar `Queue` para simular un sistema de atención (como una fila de personas en una tienda)?
