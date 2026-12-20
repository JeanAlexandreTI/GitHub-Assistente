import requests as req
from langchain.tools import tool

@tool
def consultar_repositorio(owner: str, repo: str) -> dict:
    """
    Consulta informacoes de um repositorio publico do GitHub.
    
    Recebe o proprietario e o nome do repositorio.
    Retorna informacoes como estrelas, forks, linguagem e descricao.
    """

    url = f"https://api.github.com/repos/{owner}/{repo}"

    try:
        resposta = req.get(url, timeout=10)

        if resposta.status_code == 404:
            return{"erro":"Respositorio nao encontrado."}

        resposta.raise_for_status()
        dados=resposta.json()

        return {
            "name":dados["name"],
            "descricao":dados["description"],
            "estrelas":dados["stargazers_count"],
            "forks":dados["forks_count"],
            "linguagem":dados["language"]
        }
    except req.RequestException:
        return {"erro":"Nao foi possivel consultar a API."}


@tool
def consultar_user(user_github:str) ->dict:
    """
    Consulta informacoes sobre o usuario do GitHub.

    Recebe o proprietario e retorna informacoes como tecnologias usadas,
    breve resumo da descricao do perfil e a principal area de atuacao.
    """

    url = f"https://api.github.com/users/{user_github}"

    try:
        resposta = req.get(url, timeout=10)

        if resposta.status_code == 404:
            return {"erro":"usuario nao encontrado"}

        resposta.raise_for_status()
        dados= resposta.json()

        return {
            "nome": dados["name"],
            "descricao": dados["bio"],
            "area": dados["company"],
            "tecnologias": dados["hireable"]
        }
    except req.RequestException:
        return {"erro":"Nao foi possivel consultar a API."}
