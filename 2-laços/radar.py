velocidade= int(input("digite a velocidade do veiculo:"))

multa=(velocidade - 80) * 7

print("A velocidade do veículo é:", velocidade)

if velocidade <= 80:
    print("O veículo está dentro do limite permitido")
else:
    print("O veículo está fora do limite permitido, multa de:", multa)