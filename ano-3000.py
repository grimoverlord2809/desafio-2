# Escreva um programa em python para calcular a idade que voce terá em um ano futuro. 
# O programa deve solicitar o ano de nascimento do usuario e o ano futuro para o qual 
# ele quer saber a idade. 
# Em seguida, o programa deve calcular e 
# exibir a idade que o usuario terá no ano futuro.
print ("Em que ano voce nasceu?")
nascimento = (input())
nascimento = int(nascimento)
# calcular a idade que terei em 2026
print ("para qual ano voce quer saber sua idade?")
ano_futuro = int(input())
# calcular a idade que terei no ano futuro
idadeEmFuturo = ano_futuro - nascimento
print ( "Em", ano_futuro, "você terá", idadeEmFuturo, "anos.")