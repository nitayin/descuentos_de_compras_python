# Solicita el total de la compra en Bolivianos (Bs)
total_compra = input("Ingresa el total de la compra en Bs: ")
monto_compra = float(total_compra)

# Verificamos que el total de la compra sea un valor positivo
if monto_compra < 0:
    print("El total de la compra no puede ser negativo.")

else:

    descuento_base_porcentaje = 0

    # Aplicamos descuentos según el monto de la compra
    if monto_compra >= 500:
        descuento_base_porcentaje = 25
    elif 300 <= monto_compra <= 499:
        descuento_base_porcentaje = 15
    elif 100 <= monto_compra <= 299:
        descuento_base_porcentaje = 5
    else: # monto_compra < 100 -> si no cumple ninguna funcion
        descuento_base_porcentaje = 0 # Sin descuento

    # Calcula el monto del descuento base
    monto_descuento_base = monto_compra * (descuento_base_porcentaje / 100)
    total_despues_base = monto_compra - monto_descuento_base #total de la compra con el descuento base

    descuento_adicional_porcentaje = 0
    # Pregunta si el cliente tiene tarjeta de cliente
    tiene_tarjeta_str = input("¿Tiene tarjeta de cliente? (si/no): ").lower()

    if tiene_tarjeta_str == "si": #solo aplica si el cliente responde si
        descuento_adicional_porcentaje = 5
    else: #si el cliente responde con otra letra no aplicara el descuento adicional
        descuento_adicional_porcentaje = 0

    # Calcula el monto del descuento adicional sobre el total ya descontado
    monto_descuento_adicional = total_despues_base * (descuento_adicional_porcentaje / 100)
    total_final = total_despues_base - monto_descuento_adicional

    # Imprime los resultados
    print("--- Resumen de la Compra ---")
    print(f"Total de la compra original: {monto_compra:.2f} Bs")
    print(f"Descuento base aplicado ({descuento_base_porcentaje}%): {monto_descuento_base:.2f} Bs")
    print(f"Total después del descuento base: {total_despues_base:.2f} Bs")
    print(f"Descuento adicional por tarjeta ({descuento_adicional_porcentaje}%): {monto_descuento_adicional:.2f} Bs")
    print(f"Total a pagar: {total_final:.2f} Bs") 