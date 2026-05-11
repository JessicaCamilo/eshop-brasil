import streamlit as st
from pymongo import MongoClient
import pandas as pd

# conexão MongoDB
client = MongoClient("mongodb://mongodb:27017/")
db = client["eshop"]
colecao = db["clientes"]

st.title("E-Shop Brasil - Gestão de Clientes")

menu = st.sidebar.selectbox(
    "Menu",
    ["Inserir", "Visualizar", "Editar", "Excluir"]
)

# INSERIR
if menu == "Inserir":
    st.header("Inserir Cliente")

    nome = st.text_input("Nome")
    email = st.text_input("Email")
    cidade = st.text_input("Cidade")

    if st.button("Salvar"):
        dados = {
            "nome": nome,
            "email": email,
            "cidade": cidade
        }

        colecao.insert_one(dados)
        st.success("Cliente inserido com sucesso!")

# VISUALIZAR
elif menu == "Visualizar":
    st.header("Lista de Clientes")

    dados = list(colecao.find())

    if dados:
        for item in dados:
            item["_id"] = str(item["_id"])

        df = pd.DataFrame(dados)
        st.dataframe(df)

# EDITAR
elif menu == "Editar":
    st.header("Editar Cliente")

    email_busca = st.text_input("Digite o email do cliente")

    novo_nome = st.text_input("Novo nome")
    nova_cidade = st.text_input("Nova cidade")

    if st.button("Atualizar"):
        colecao.update_one(
            {"email": email_busca},
            {"$set": {
                "nome": novo_nome,
                "cidade": nova_cidade
            }}
        )

        st.success("Cliente atualizado!")

# EXCLUIR
elif menu == "Excluir":
    st.header("Excluir Cliente")

    email_excluir = st.text_input("Digite o email")

    if st.button("Excluir"):
        colecao.delete_one({"email": email_excluir})
        st.success("Cliente removido!")