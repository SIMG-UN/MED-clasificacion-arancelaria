from pathlib import Path
from typing import Dict
import pandas as pd

root = Path(__file__).resolve().parent.parent

secc_file = root / 'db' / 'secs.csv'
cap_file = root / 'db' / 'caps.csv'
part_file = root / 'db' / 'parts.csv'

def get_classes_notes(height : int, hierarchy : Dict) -> str:
    classes = "**índice - clase** \n\n\n"

    if height == 0:
        df = pd.read_csv(secc_file, sep=',')
        for row in range(df.shape[0]):
            classes += f"{df.iloc[row, 0]} - {df.iloc[row, 1].lower()}"
            classes += "\n\n"
        return classes
    
    if height == 1:
        df = pd.read_csv(cap_file, sep=',')
        secc = hierarchy["secc"]
        filtro = (df["seccion"] == secc)
        df = df[filtro]
        for row in range(df.shape[0]):
            classes += f"{df.iloc[row, 0]} - {df.iloc[row, 1].lower()}"
            classes += "\n\n"
        return classes
    
    if height == 2:
        df = pd.read_csv(part_file, sep=',')
        secc = hierarchy["secc"]
        cap = hierarchy["cap"]
        filtro = (df["seccion"] == secc) | (df["capitulo"] == cap)
        df = df[filtro]
        for row in range(df.shape[0]):
            classes += f"{df.iloc[row, 2]} - {df.iloc[row, 1]}"
            classes += "\n\n"
        return classes
    
    
    
