#Modularizar

def sumar (a , b):
    return a + b

def restar (a , b):
    return a - b

def multiplicar (a , b):
    return a * b

def dividir (a , b):
    if b == 0:
        raise ValueError("error al dividir por cero")
    return a / b

def calculadora_simple (operacion , a, b):
    try:
        a = int(a) 
        b = int (b)
    
        if operacion == 'sumar':
            return sumar (a,b)
        elif operacion == 'restar':
            return restar (a,b)
        elif operacion == 'dividir':
            return dividir (a,b)
        elif operacion == 'multiplicar':
            return multiplicar (a,b)
        else:
            return KeyError ('Operacion no valida')
    except ZeroDivisionError:
        return 'Error: No se puede dividir por cero'
    except ValueError:
        return 'Error : Los valores ingresados deben ser numericos'

#print (calculadora_simple('sumar' , 1, 1))
#print (calculadora_simple('restar' , 1, 1))
#print (calculadora_simple('dividir' , 1, 1))
#print (calculadora_simple('multiplicar' , 1, 0))


#print ('Calculadora Simple')
#print ('Escriba salir para terminar')

#while True:
#    operacion = input("Ingrese la operación (sumar, restar, multiplicar, dividir): ").lower()
    
#    if operacion == "salir":
#       print("¡Gracias por usar la calculadora! ")
#        break

#    a = input("Ingrese el primer número: ")
#    if a.lower() == "salir":
#        print("¡Gracias por usar la calculadora! ")
#        break

#    b = input("Ingrese el segundo número: ")
#    if b.lower() == "salir":
#        print("¡Gracias por usar la calculadora! ")
#        break

#    resultado = calculadora_simple(operacion, a, b)
#    print(f"Resultado: {resultado}\n")
