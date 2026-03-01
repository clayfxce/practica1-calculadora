import socket
import threading

def manejar_cliente(cliente, direccion):
    print(f"Conectado a: {direccion}")

    while True:
        mensaje = cliente.recv(1024)

        if not mensaje or mensaje.decode() == "salir":
            print(f"Cliente {direccion} desconectado.")
            break

        print(f"{direccion} dice: {mensaje.decode()}")

        partes = mensaje.decode().split()

        if len(partes) != 3:
            cliente.send("ERROR: Formato incorrecto. Usa: NUMERO1 OPERACION NUMERO2".encode())
            continue

        try:
            n1 = float(partes[0])
            operacion = partes[1]
            n2 = float(partes[2])

            if operacion == '+':
                resultado = n1 + n2
            elif operacion == '-':
                resultado = n1 - n2
            elif operacion == '*':
                resultado = n1 * n2
            elif operacion == '/':
                if n2 == 0:
                    cliente.send("ERROR: No ers posible dividir entre 0".encode())
                    continue
                resultado = n1 / n2
            else:
                cliente.send(f"ERROR: No se reconoce la operacion: '{operacion}'".encode())
                continue

            print(f"Operacion: {n1} {operacion} {n2} = {resultado}")
            cliente.send(str(resultado).encode())

        except ValueError:
            cliente.send("ERROR: Los valores deben ser numeros".encode())

    cliente.close()

servidor = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
servidor.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
servidor.bind(("127.0.0.1", 5000))
servidor.listen(5)
print("Servidor esperando conexion...")

try:
    while True:
        cliente, direccion = servidor.accept()
        hilo = threading.Thread(target=manejar_cliente, args=(cliente, direccion))
        hilo.daemon = True
        hilo.start()

except KeyboardInterrupt:

    print("\nServidor cerrado correctamente")
finally:
    servidor.close()
