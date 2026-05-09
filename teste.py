#calculadora 

import os 


class Calculadora():
    num1: int
    num2: int


    def ver_numeros(self, num1, num2):
        return num1, num2
    

    def somar_numeros(self, num1, num2):

        somar = num1 + num2
        return somar
    
    def subtrair_numeros(self, num1, num2):

        subtrair = num1 - num2
        return subtrair
    
    def dividir_numeros(self, num1, num2):

        dividir = num1 / num2
        return dividir
    
    def multiplicar_numeros(self, num1, num2):

        multiplicar = num1 * num2
        return multiplicar
    

calc = Calculadora()

num1 = 5
num2 = 10

resultado = calc.somar_numeros(num1, num2)

print(resultado)