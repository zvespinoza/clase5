#Inicio del programa
def cajero_automatico():
#Variables iniciales
    saldo = 5000
    pin_correcto = "1234"
    retiro_maximo = 1000
    deposito_maximo = 5000
    historial = []

#Lista de transacciones
    retiro_maximo = 1000       
    deposito_maximo = 5000
    historial = []

print("=== BIENVENIDO AL CAJERO AUTOMÁTICO ===")

# Validar el PIN
def validar_pin(pin_correcto, max_intentos=3):
    for intento in range(max_intentos):
        pin = input("Ingrese su PIN de 4 dígitos: ")
        if pin == pin_correcto:
            print("PIN correcto. Acceso concedido.\n")
            return True
        else:
            intentos_restantes = max_intentos - (intento + 1)
            print(f"PIN incorrecto. Intentos restantes: {intentos_restantes}")
    print("Ha excedido el número de intentos. Bloqueo temporal.")
    return False

# Mostrar el historial
def mostrar_historial(historial):
    if historial:
        print("\n-----Historial de transacciones-----")
        for transaccion in historial:
            print(transaccion)
    else:
        print("No hay transacciones registradas.")

# Consulta del saldo
def consultar_saldo(saldo):
    print(f"Su saldo actual es: ${saldo}")

# Deposito de dinero
def depositar_dinero(saldo, historial, deposito_maximo):
    for intento in range(3):
        monto_str = input("Ingrese el monto a depositar: ")
        if not monto_str.isdigit():
            print("Ingrese un valor numérico válido.")
        else:
            monto = int(monto_str)
            if monto <= 0:
                print("El monto debe ser positivo.")
            elif monto > deposito_maximo:
                print(f"No puede depositar más de ${deposito_maximo} a la vez.")
            else:
                saldo += monto
                historial.append(f"Depósito: +${monto} | Saldo: ${saldo}")
                print(f"Depósito exitoso. Nuevo saldo: ${saldo}")
                return saldo, historial
        print(f"Intento {intento + 1} de 3 fallido.")
    print("No se pudo realizar el depósito. Intente más tarde.")
    return saldo, historial

# Retiro del dinero
def retirar_dinero(saldo, historial, retiro_maximo):
    for intento in range(3):
        monto_str = input("Ingrese el monto a retirar: ")
        if not monto_str.isdigit():
            print("Ingrese un valor numérico válido.")
        else:
            monto = int(monto_str)
            if monto <= 0:
                print("El monto debe ser positivo.")
            elif monto > retiro_maximo:
                print(f"No puede retirar más de ${retiro_maximo} a la vez.")
            elif monto > saldo:
                print("Saldo insuficiente.")
            else:
                saldo -= monto
                historial.append(f"Retiro: -${monto} | Saldo: ${saldo}")
                print(f"Retiro exitoso. Nuevo saldo: ${saldo}")
                return saldo, historial
        print(f"Intento {intento + 1} de 3 fallido.")
    print("No se pudo realizar el retiro. Intente más tarde.")
    return saldo, historial

# Cambio de PIN
def cambiar_pin(pin_correcto):
    pin_actual = input("Ingrese su PIN actual: ")
    if pin_actual != pin_correcto:
        print("PIN actual incorrecto.")
        return pin_correcto
    for intento in range(3):
        nuevo_pin = input("Ingrese su nuevo PIN de 4 dígitos: ")
        if len(nuevo_pin) != 4 or not nuevo_pin.isdigit():
            print("El PIN debe tener 4 dígitos numéricos.")
        elif nuevo_pin == pin_correcto:
            print("El nuevo PIN no puede ser igual al anterior.")
        else:
            print("PIN actualizado correctamente.")
            return nuevo_pin
        print(f"Intento {intento + 1} de 3 fallido.")
    print("No se pudo cambiar el PIN. Intente más tarde.")
    return pin_correcto

# Menú principal
def menu_principal(saldo, historial, pin_correcto, retiro_maximo, deposito_maximo):
    menu_activo = True
    while menu_activo:
        print("\n=== MENÚ PRINCIPAL ===")
        print("1. Consultar saldo")
        print("2. Depositar dinero")
        print("3. Retirar dinero")
        print("4. Ver historial")
        print("5. Cambiar PIN")
        print("6. Salir")
        opcion = input("Seleccione una opción (1-6): ")

        if opcion == "1":
            consultar_saldo(saldo)
        elif opcion == "2":
            saldo, historial = depositar_dinero(saldo, historial, deposito_maximo)
        elif opcion == "3":
            saldo, historial = retirar_dinero(saldo, historial, retiro_maximo)
        elif opcion == "4":
            mostrar_historial(historial)
        elif opcion == "5":
            pin_correcto = cambiar_pin(pin_correcto)
        elif opcion == "6":
            print("Saliendo del sistema. Gracias por su visita.")
            menu_activo = False
        else:
            print("Opción inválida. Intente nuevamente.")
    return saldo, historial, pin_correcto

# Ejecutar cajero automático
if validar_pin(pin_correcto):
    saldo, historial, pin_correcto = menu_principal(saldo, historial, pin_correcto, retiro_maximo, deposito_maximo)
