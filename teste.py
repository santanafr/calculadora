"""
ano_atual = input("digite o ano atual: ")
ano_nasc = input("digite o ano do seu nascimento: ")

idade = int(ano_atual) - int(ano_nasc)
print("sua idade é: ", idade)

"""

"""
while True: 
     print("\nescolha qual operação matematica deseja realizar -+*/: ")
     print("soma: +")
     print("subtração: -")
     print("multiplicação: *")
     print("divisao: /")
     print("digite 'sair' para encerrar o progrrama")

     operação = input("digite a operação desejada: ")

     if operação == "sair":
       print(" encerrado o programa")
       break

     numero1 = float(input("digite o primeiro numero: "))
     numero2 = float(input("digite o segundo numero: "))

     if operação == "+":
         resultado = int(numero1) +  int(numero2)
         print(" o resultado da soma é: ",resultado)
     elif operação == "-":
         resultado = int(numero1) -  int(numero2)
         print(" o resultado da subtração é: ",resultado)
     elif operação == "*":
         resultado = int(numero1) *  int(numero2)
         print(" o resultado da multiplicação é: ",resultado)
     elif operação == "/":
         if numero2 == 0:
           print("erro: divisão por zero não é permitida.")
         else:
            resultado = int(numero1) /  int(numero2)
            print(" o resultado da divisão é: ",resultado)
     
     else:
       print("operação invalida")



"""
"""
import mysql.connector  

mydb = mysql.connector.connect(
  host="localhost",
  user="pedro",
  password="992186374",
  database="banco1"
)

cursor = mydb.cursor()

cursor.execute("SELECT * FROM tabela1 WHERE firstname = 'pedro'")

"""

nome = input()