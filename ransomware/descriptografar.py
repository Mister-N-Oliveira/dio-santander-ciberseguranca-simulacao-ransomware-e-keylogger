import os
from cryptography.fernet import Fernet

def carregar_chave():
    # Lê a chave que foi gerada pelo ransomware
    return open("chave.key", "rb").read()

def descriptografar_arquivo(arquivo, chave):
    f = Fernet(chave)
    with open(arquivo, "rb") as file:
        dados_encriptados = file.read()
    
    # Tenta descriptografar. Se o arquivo não estiver criptografado (ex: LEIA ISSO.txt), ele ignora.
    try:
        dados_desencriptados = f.decrypt(dados_encriptados)
    except Exception:
        return False # Retorna Falso se não conseguir descriptografar

    with open(arquivo, "wb") as file:
        file.write(dados_desencriptados)
    return True

def encontrar_arquivos(diretorio):
    lista = []
    for raiz, _, arquivos in os.walk(diretorio):
        for nome in arquivos:
            caminho = os.path.join(raiz, nome)
            # Ignora o próprio script, a chave e o arquivo de resgate
            if nome != "desencriptar.py" and not nome.endswith(".key") and "LEIA ISSO" not in nome:
                lista.append(caminho)
    return lista 

def main():
    chave = carregar_chave()
    arquivos = encontrar_arquivos("test_files")
    
    contador = 0
    for arquivo in arquivos:
        if descriptografar_arquivo(arquivo, chave):
            contador += 1
            
    print(f"Sucesso! {contador} arquivo(s) foram descriptografados.")

if __name__ == "__main__":
    main()
