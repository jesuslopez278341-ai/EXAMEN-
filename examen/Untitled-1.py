ARCHIVO_VENTAS = "ventas.txt"
UMBRAL_DESCUENTO = 1000.00
DESC = 0.10 # 10%

# Define la función para mostrar el menú, similar a 'mostrar_menu()' en la imagen
def mostrar_menu():
    """Imprime las opciones del sistema de la tienda."""
    print("\n--- 🎮 TIENDA DE VIDEOJUEGOS 🎮 ---")
    print("1. Registrar una venta")
    print("2. Mostrar todas las ventas")
    print("3. Calcular total y descuento")
    print("4. Salir del sistema")
    print("-----------------------------------")
    
while True:
    mostrar_menu()
    opcion = input("Opción: ")

    # --- 1. Registrar una venta ---
    if opcion == "1":
        try:
            nombre = input("Nombre del juego: ")
            precio = float(input("Precio ($): "))
            if precio <= 0: raise ValueError
            
            with open(ARCHIVO_VENTAS, "a", encoding='utf-8') as f:
                f.write(f"{nombre},{precio:.2f}\n")
            print(f"✅ Venta de '{nombre}' agregada.")
        except ValueError:
            print("❌ Error: El precio debe ser un número positivo.")
        except Exception:
            print(f"❌ Error al intentar escribir en {ARCHIVO_VENTAS}.")

    # --- 2. Mostrar todas las ventas ---
    elif opcion == "2":
        try:
            print("\n--- HISTORIAL DE VENTAS ---")
            with open(ARCHIVO_VENTAS, "r", encoding='utf-8') as f:
                contenido = f.readlines()
                if not contenido:
                    print("📜 No hay ventas registradas.")
                else:
                    for linea in contenido:
                        nombre, precio_str = linea.strip().split(",")
                        print(f"Juego: {nombre:<20} | Precio: ${float(precio_str):.2f}")
        except FileNotFoundError:
            print("📜 Todavía no se ha registrado ninguna venta (archivo no existe).")
        except Exception as e:
            print(f"⚠️ Error al leer o procesar ventas: {e}")

    # --- 3. Calcular total y descuento ---
    elif opcion == "3":
        total_ventas = 0.0
        try:
            with open(ARCHIVO_VENTAS, "r", encoding='utf-8') as f:
                for linea in f:
                    try:
                        precio = float(linea.strip().split(",")[1])
                        total_ventas += precio
                    except Exception:
                        continue 

            print("\n--- CÁLCULO DE TOTAL ---")
            print(f"Total de ventas brutas: ${total_ventas:.2f}")
            
            if total_ventas > UMBRAL_DESCUENTO:
                monto_descuento = total_ventas * DESC
                total_final = total_ventas - monto_descuento
                print(f"🎉 ¡Descuento 10% aplicado! (-${monto_descuento:.2f})")
                print(f"Total FINAL: ${total_final:.2f}")
            else:
                total_final = total_ventas
                print(f"El total no supera ${UMBRAL_DESCUENTO:.2f}. No hay descuento.")
                print(f"Total FINAL: ${total_final:.2f}")

        except FileNotFoundError:
            print("📜 No hay ventas para calcular. Total: $0.00")


    # --- 4. Salir del sistema ---
    elif opcion == "4":
        print("\n👋 ¡Gracias por usar el sistema! Saliendo...")
        break # Rompe el ciclo while
        
    else:
        print("\n⚠️ Opción no válida. Por favor, intente de nuevo.")