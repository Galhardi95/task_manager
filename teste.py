import json
from pathlib import Path

caminho = Path("tarefas_teste.json")

# 1. Ler
with open (caminho, "r", encoding="utf-8") as arquivo:
    tasks = json.load(arquivo)
    # print(tasks[0]["titulo"])

for task in tasks:
    print(f"{task["titulo"]}")