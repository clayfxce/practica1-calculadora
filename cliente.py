import socket

cliente = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
cliente.connect(("127.0.0.1", 5000))

while True:
    print("\n--- CACLCULADORA CLIENTE/SERVIDOR ---")
    n1 = input("Ingrese el primer numero (o 'salir'): ")

    if n1.lower() == 'salir':
        cliente.send("salir".encode())
        print("Cerrando conexion...")
        break

    operacion = input("Ingrese la operacion (+, -, *, /): ")
    n2 = input("Ingrese el segundo numero: ")

    mensaje = f"{n1} {operacion} {n2}"
    cliente.send(mensaje.encode())

    respuesta = cliente.recv(1024)
    print(f"Resultado: {respuesta.decode()}")

    otra = input("¿Desea hacer otra operacion? (s/n): ")
    if otra.lower() != 's':
        cliente.send("salir".encode())
        print("Cerrando conexion...")
        break

cliente.close()