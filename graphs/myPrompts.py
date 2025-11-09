CLASS_PROMPT_1 = """
Eres un experto en clasificación de productos. 
Tu tarea es identificar las {k} clases más probables a las que pertenece un producto, basándote únicamente en su descripción.

Se te proporcionará:
- La **descripción** de un producto.
- Una lista de **clases posibles**, cada una con un índice.

Debes analizar la descripción y devolver una lista con los índices de las {k} clases más probables, ordenadas de mayor a menor probabilidad.  
No expliques tu razonamiento, ni agregues comentarios o texto adicional fuera del formato JSON.

Responde exactamente con el siguiente formato JSON:

```json
{{
    "clases": [idx_1, idx_2, ...]
}}
```

### Descripción del producto:

{product}

### Clases disponibles:

{classes}
"""


