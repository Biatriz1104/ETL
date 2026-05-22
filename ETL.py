import pandas as pd
import json
import requests


users = pd.read_json("users.json")
ids = pd.read_csv("ids.csv")


user = users[users["id"]==1].iloc[0]

def gerador_de_noticias_personalizadas(user):
    resposta = requests.post(
      "http://localhost:11434/api/generate",
      json={
        "model":"phi3",
        "prompt":  f"crie uma menssagem para {user['name']} levando em consideração seus interesses :{user['interesses']}, assim crie uma propaganda curta para nossos serviçoes de gestão financeira.",
        "stream" : False
      }
    )
    dados = resposta.json()
    #print(dados["response"])
    user["news"].append(
        dados["response"]
    )
    users.to_json("users.json",orient="records", indent=4)

idss = ids["id"]
for id in idss:
  user = users[users["id"]==id].iloc[0]
  gerador_de_noticias_personalizadas(user)