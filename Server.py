#Server script
import socket

#Server configuration
HOST = "127.0.0.1"
PORT = 5000


def start_server():
    #Initialize TCP socket
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    try:
        #Allow reuse of the address
        server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

        #Bind the socket to the specified host and port
        server.bind((HOST, PORT))
        #Listen for incoming connections
        server.listen(5)

        print(f"Server listening on {HOST}:{PORT}")
        print("Waiting for client connection...")

        #Accept incoming client connection
        connection, address = server.accept()

        with connection:
            print(f"Connected to client: {address}")

            while True:
                #Recieve message from the client
                data = connection.recv(1024)

                #Check for client disconnection
                if not data:
                    print("Client disconnected.")
                    break

                message = data.decode("utf-8")
                print(f"Client says: {message}")

                #Process the message and send a response back to the client
                response = f"Server received: {message}"
                #Send the response back to the client
                connection.sendall(response.encode("utf-8"))

                print(f"Response sent: {response}")

    except KeyboardInterrupt:
        print("\nServer stopped.")

    except OSError as error:
        print(f"Server error: {error}")

    finally:
        server.close()
        print("Server socket closed.")


if __name__ == "__main__":
    start_server()