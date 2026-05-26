nome = input("Qual o seu nome? ")
idade = int(input("Quantos anos você tem? "))

# processamento (cálculo)
ano_atual = 2026
ano_nascimento = ano_atual - idade

# saída de dados 
print(f"\n Olá{nome}!")
print(f"Você tem {idade} anos.")
print(f"você provavelente nasceu em {ano_nascimento}.")
