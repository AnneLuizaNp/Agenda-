# FORMULÁRIO DE FEMINICÍDIO

cadastros = []

while True:
    print("\n" + "="*30)
    print(" CADASTRO DE FEMINICÍDIO")
    print("="*30)
    
    mul = {}
    
    # 1. Nome da víctima
    mul["nome"] = input("Nome da vítima: ")
    
    # 2. Idade
    mul["idade"] = input("Idade: ")
    
    # 3. Telefone (apenas 11 números)
    while True:
        tel = input("Telefone (11 números): ")
        if tel.isdigit() and len(tel) == 11:
            mul["telefone"] = tel
            break
        else:
            print("❌ Erro: Digite exatamente 11 números!")
    
    # 4. Endereço
    mul["endereco"] = input("Endereço: ")
    
    # 5. Nome do marido
    mul["marido"] = input("Nome do marido: ")
    
    # 6. Tempo de casamento
    mul["tempo_casamento"] = input("Tempo de casamento (anos): ")
    
    # 7. Marido usa droga/álcool?
    resp = input("Marido usa droga/álcool? (S/N): ").upper()
    mul["droga_alcool"] = resp
    
    # 8. Tem filhos?
    resp = input("Tem filhos? (S/N): ").upper()
    if resp == "S":
        mul["tem_filhos"] = "Sim"
        mul["qtd_filhos"] = input("Quantos? ")
        mul["anos_filho"] = input("Idade do(s) filho(s): ")
    else:
        mul["tem_filhos"] = "Não"
        mul["qtd_filhos"] = "0"
        mul["anos_filho"] = "0"
    
    # 9. Já houve ameaças de morte?
    resp = input("Já houve ameaças de morte? (S/N): ").upper()
    mul["ameacas"] = resp
    
    # 10. Já fez Boletim de Ocorrência?
    resp = input("Já fez Boletim de Ocorrência? (S/N): ").upper()
    mul["bo"] = resp
    
    # 11. Já teve outros casos de feminicídio?
    resp = input("Já teve outros casos? (S/N): ").upper()
    mul["outros_casos"] = resp
    
    # 12. Já buscou ajuda?
    resp = input("Já buscou ajuda? (S/N): ").upper()
    mul["buscou_ajuda"] = resp
    
    # 13. A criança está sendo afetada?
    resp = input("Criança afetada? (S/N): ").upper()
    mul["crianca_afetada"] = resp
    
    # 14. Já buscou hospital?
    resp = input("Já buscou hospital? (S/N): ").upper()
    mul["buscou_hospital"] = resp
    
    # 15. Tipo de femminicídio
    print("1 - Íntimo")
    print("2 - Não Íntimo")
    op = input("Tipo: ")
    
    if op == "1":
        mul["tipo"] = "Íntimo"
    elif op == "2":
        mul["tipo"] = "Não Íntimo"
    else:
        mul["tipo"] = "Outro"
    
    # 16. Medidas protetivas?
    resp = input("Medidas protetivas? (S/N): ").upper()
    mul["medidas"] = resp
    
    cadastros.append(mul)
    
    # Continuar?
    cont = input("\nDeseja cadastrar nova ocorrência? (S/N): ").upper()
    if cont != "S":
        break

# Mostrar resultados
print("\n" + "="*30)
print(" LISTA DE CADASTRADOS")
print("="*30)

for i, m in enumerate(cadastros, 1):
    print(f"\n--- {i} ---")
    print(f"Nome: {m['nome']}")
    print(f"Idade: {m['idade']}")
    print(f"Telefone: {m['telefone']}")
    print(f"Endereço: {m['endereco']}")
    print(f"Marido: {m['marido']}")
    print(f"Tempo de casamento: {m['tempo_casamento']} anos")
    print(f"Marido usa droga/álcool: {m['droga_alcool']}")
    print(f"Filhos: {m['tem_filhos']} ({m['qtd_filhos']}) - Anos: {m['anos_filho']}")
    print(f"Ameaças de morte: {m['ameacas']}")
    print(f"B.O.: {m['bo']}")
    print(f"Outros casos: {m['outros_casos']}")
    print(f"Buscou ajuda: {m['buscou_ajuda']}")
    print(f"Criança afetada: {m['crianca_afetada']}")
    print(f"Buscou hospital: {m['buscou_hospital']}")
    print(f"Tipo: {m['tipo']}")
    print(f"Medidas: {m['medidas']}")

print(f"\nTotal: {len(cadastros)}")