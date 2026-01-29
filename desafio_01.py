# --- PARTE 1: VARIÁVEIS ---
nome = "Yuri Cainan"
idade = 14
estudando_python = True
horas_por_semana = 3 * 2
horas_por_mes = horas_por_semana * 4
minutos_por_mes = horas_por_mes * 60

print(f"Olá, meu nome é {nome} e tenho {idade} anos.")
print(f"Eu vou estudar {horas_por_mes} horas de Python por mês!")
print(f"Isso dá um total de {minutos_por_mes} minutos de estudo!")


# --- DESAFIO 01 ---
# Crie uma variável chamada 'horas_por_semana' (3 dias * 2 horas)
# Crie uma variável 'horas_por_mes' multiplicando a anterior por 4.
# Use o print para mostrar: "Eu vou estudar X horas de Python por mês!"
# python desafio_01.py

# --- DESAFIO EXTRA ---


# Usando uma condicional (IF)
if horas_por_mes >= 20:
    print("Meta excelente! Você vai aprender muito rápido.")
else:
    print("Bom começo, mas tente estudar um pouco mais se puder.")