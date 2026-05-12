import os
os.system("cls")
# Requisitos Generales
# •	El programa debe funcionar usando un menú repetitivo con while. 
# •	Debes usar: 
# o	while 
# o	for 
# o	range 
# o	if, elif, else 
# •	El programa solo debe terminar cuando el usuario seleccione la opción Salir. 
# •	Si el usuario ingresa una opción incorrecta, mostrar: 
# Opción no válida
# ________________________________________
# Menú del Sistema
# ========= BANCO FINANCIERO =========
# 
# 1. Mostrar cuotas de ahorro
# 2. Simular depósito acumulado
# 3. Tabla de crédito
# 4. Contar clientes atendidos
# 5. Salir
# 
# Seleccione una opción:
# ________________________________________
# Descripción de las Opciones
# Opción 1 — Mostrar cuotas de ahorro
# El usuario debe ingresar un monto de ahorro mensual y el número de meses.
# El programa debe mostrar cuánto dinero llevará acumulado mes a mes.
# Ejemplo
# Ingrese ahorro mensual: 10000
# Ingrese cantidad de meses: 4
# 
# Mes 1: 10000
# Mes 2: 20000
# Mes 3: 30000
# Mes 4: 40000
# Debe resolverse usando for.
# ________________________________________
# Opción 2 — Simular depósito acumulado
# El sistema debe pedir depósitos al usuario hasta que escriba 0.
# Al finalizar, mostrar:
# •	Total acumulado 
# •	Cantidad de depósitos realizados 
# Ejemplo
# Ingrese depósito: 5000
# Ingrese depósito: 3000
# Ingrese depósito: 2000
# Ingrese depósito: 0
# 
# Total acumulado: 10000
# Cantidad de depósitos: 3
# Debe resolverse usando while.
# ________________________________________
# Opción 3 — Tabla de crédito
# El usuario ingresará un monto y el sistema mostrará una tabla multiplicando ese monto desde 1 hasta 12.
# Ejemplo
# Ingrese monto del crédito: 20000
# 
# 20000 x 1 = 20000
# 20000 x 2 = 40000
# ...
# 20000 x 12 = 240000
# Debe resolverse usando for y range.
# ________________________________________
# Opción 4 — Contar clientes atendidos
# El usuario debe ingresar la cantidad de clientes atendidos en el día.
# El sistema debe mostrar una cuenta desde 1 hasta la cantidad ingresada.
# Ejemplo
# Ingrese cantidad de clientes: 5
# 
# Cliente atendido N°1
# Cliente atendido N°2
# Cliente atendido N°3
# Cliente atendido N°4
# Cliente atendido N°5
# ________________________________________
# Opción 5 — Salir
# El programa debe finalizar mostrando:
# Gracias por utilizar el sistema financiero
deposito = 0
cantidad = 0
try:
    while True:
        print("Menú del sistema")
        print("========= BANCO FINANCIERO =========\n1. Mostrar cuotas de ahorro\n2. Simular depósito acumulado\n3. Tabla de crédito\n4. Contar clientes atendidos\n5. Salir")
        opcion = int(input("Escoja una opción:\n"))
        if opcion not in range(1,6):
            print("Opción no válida")
        if opcion == 1:
            print("---Mostrar ahorro mensual esperado---")
            ahorro = int(input("Ingrese ahorro mensual:\n"))
            mes = int(input("Ingrese la cantidad de meses:\n"))
            while mes < 1:
                print("Cantidad de meses ingresada inválida.\n Vuelva a intentarlo y recuerde que el mes no puede ser menor o igual a 0")
                mes = int(input("Ingrese la cantidad de meses:\n"))
            for x in range(0,mes):
                acum = ahorro * (x + 1)
                print(f"Mes {x + 1}: {acum}")
        elif opcion == 2:
            print("---Simulador de depósito acumulado---")
            while True:
                suma = int(input("Ingrese depósito:\n"))
                deposito = deposito + suma
                if suma > 0:
                    cantidad = cantidad + 1
                if suma == 0:
                    print(f"Total acumulado:\n{deposito}")
                    print(f"Cantidad de depósitos:\n{cantidad}")
                    break
        elif opcion == 3:
            print("---Tabla de crédito---")
            credit = int(input("Ingrese monto del crédito:\n"))
            while credit < 0:
                print("Valor ingresado inválido. Recuerde que el monto debe ser mayor a 0, intentelo nuevamente.")
                credit = int(input("Ingrese monto del crédito:\n"))
            if credit > 0:
                print("Tabla de crédito:")
                for x in range(0,12):
                    mult = credit * (x + 1)
                    print(f"{credit} x {x + 1} = {mult}")
            
        elif opcion == 4:
            print("---Cantidad de clientes atendidos---")
            client = int(input("Ingrese la cantidad de clientes atendidos:\n"))
            while client < 1:
                print("Valor ingresado no válido. Intentelo nuevamente, recuerde que el valor debe ser mayor o igual a 1.")
                client = int(input("Ingrese la cantidad de clientes atendidos:\n"))
            if client >= 1:
                for x in range(0,client):
                    print(f"Cliente atendido N°{x + 1}")
            
        elif opcion == 5:
            print("Gracias por utilizar el sistema financiero.")
            break
except:
    print("Valor ingresado no es correcto.")