import os
from dotenv import load_dotenv
from graphs.myPrompts import CLASS_PROMPT_1

from langchain_ollama import ChatOllama
from langchain_core.output_parsers import JsonOutputParser

from typing import TypedDict, List
from langgraph.graph import StateGraph, START, END

load_dotenv()
SERVER_AI_URL = os.getenv("SERVER_AI_URL")

model = "gpt-oss:20b"
llm = ChatOllama(model=model, temperature=0, base_url=SERVER_AI_URL)

parser = JsonOutputParser()

class State(TypedDict):
    # Estados iniciales
    k : int
    product : str
    classes : str

    top_k : List



def secc_node(state : State) -> State:
    print("==="*4 + " secc_node \n\n")
    k = state["k"]
    product = state["product"]
    classes= state["classes"]

    prompt = CLASS_PROMPT_1.format(k=k, product=product, classes=classes)
    response = llm.invoke(prompt)
    print(response.content)

    json = parser.parse(response.content)
    print("\n\n")

    return {"top_k":json["clases"]}



builder = StateGraph(State)

builder.add_node("secc_node", secc_node)

builder.add_edge(START, "secc_node")
builder.add_edge("secc_node", END)


graph1 = builder.compile()
