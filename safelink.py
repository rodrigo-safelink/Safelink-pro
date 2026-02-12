import time
import os

# Define o nome do arquivo onde salvaremos o nome
arquivo_nome = "usuario.txt"

def saudar_ceo():
    # Verifica se o arquivo já existe (se o usuário já foi salvo antes)
    if os.path.exists(arquivo_nome):
        # Lê o nome salvo no arquivo
        with open(arquivo_nome, "r") as arquivo:
            nome = arquivo.read()
            print(f"Olá novamente, {nome.upper()}! 🚀")
            print("Sistema SafeLink Pro iniciado.")
    else:
        # Se não existe, pergunta o nome
        nome = input("Olá! Qual é o seu nome, CEO? ")
        # Salva o nome no arquivo para a próxima vez
        with open(arquivo_nome, "w") as arquivo:
            arquivo.write(nome)
        print(f"\n[SISTEMA]: Prazer em te conhecer, {nome.upper()}! Guardei seu nome para a próxima.")

def safe_link_final():
    print("-----------------------------------")
    print("        🛡️ SISTEMA SAFELINK        ")
    print("  'O escudo inteligente contra fraudes'")
    print("-----------------------------------")
    
    saudar_ceo()
    
    print("\n[SISTEMA]: Iniciando varredura de segurança...")
    link = input("👉 Cole o link para análise: ")
    
    print("\n[PROCESSANDO] . . .")
    time.sleep(2) # Simulação de processamento da IA
    
    # Simulação de checagem inteligente
    if "banco" in link or ".top" in link or "promo" in link:
        print("-----------------------------------")
        print(f"🚨 ALERTA MÁXIMO, CEO! 🚨")
        print("Este link foi identificado como PHISHING.")
        print("AÇÃO: Bloqueado pela API de Segurança.")
        print("-----------------------------------")
    else:
        print("-----------------------------------")
        print("✅ Link Seguro.")
        print("AÇÃO: Acesso liberado.")
        print("-----------------------------------")

# Inicia o app oficial
safe_link_final()
