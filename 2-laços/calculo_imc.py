altura=float(input ("qual a sua altua em M: "))
peso=float(input ("qual o seu peso em kg: "))

imc= peso / (altura * altura)

print("o resultado é:", imc)

if imc <= 18.5:
    print("está abaixo do peso ideal.")
if imc > 18.5 and imc <= 24.9:
    print("está no peso ideal.")
if imc > 24.9 and imc <= 29.9:
    print("está acima do peso.")
if imc >30:
    print("está na faixa de obessidade.")