from my_utils.Node import Node
from queue import Queue
from my_utils.utils import get_classes_notes
from graphs.graph1 import graph1
from pathlib import Path
import pandas as pd


print("\n")

root = Path(__file__).resolve().parent
name = "1200_resoluciones_DIAN_dataset_1_5_Descripciones_Completas_Funcion_Composicion_Uso.xlsx"
excel_file = root / '.docs' / 'documentos' / 'Datasets de pruebas' / name
df = pd.read_excel(excel_file, sheet_name=0)

product=df.iloc[12, 0]
print(f"product: {product}\n\n")

hojas = []
rootNode = Node()

cola = Queue()
cola.put(rootNode)

"""
Agente que hace BFS, en cada paso del BFS se intenta clasificar seccion 
capitulo o partida del producto
al final se consigue una lista `hojas``en las que estan las partidas mas probables que detectó el agente.
"""
while not (cola.empty):
    print("==="*30)
    item = cola.get()
    h = item.h 
    hierarchy = item.hierarchy
    print("\n\n")
    print(f"height: {h}\n\n")
    print(f"hierarchy: {hierarchy}\n\n")

    classes = get_classes_notes(height=h, hierarchy=hierarchy)

    print/f"classes: \n\n {classes}\n\n\n\n"
    
    print("iniciando grafo")
    initial_state = {"k":3, "product":product, "classes":classes}
    response = graph1.invoke(initial_state)
    top_k = response["top_k"]

    print(f"\n\n top_k: {top_k}")
    print("\n"*20)

    if h <= 2:
        for idx in top_k:
            new_hierarchy = hierarchy.copy()
            if h == 0:
                new_hierarchy["secc"] = idx
            elif h == 1:
                new_hierarchy["cap"] = idx
            else:
                new_hierarchy["part"] = idx
            
            newNode = Node()
            newNode.h = h+1
            newNode.hierarchy = new_hierarchy
            cola.put(newNode)
    else:
        hojas = hojas + top_k
    