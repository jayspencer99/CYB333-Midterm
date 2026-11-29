#Client Script
import socket

#Server configuration
HOST = "127.0.0.1"
PORT = 5000 #Port used for testing


def start_client():
    #Initialize TCP socket
    client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    try:
        #Set connection timeout
        client_socket.settimeout(5)

        #Connect to the server
        print(f"Connecting to {HOST}:{PORT}...")
        client_socket.connect((HOST, PORT))

        print("Successfully connected to the server.")
        print("Type a message to send.")
        print("Type 'exit' to disconnect.")

        while True:
            #Get message from server
            message = input("\nEnter message: ")

            #Send exit command
            if message.lower() == "exit":
                print("Disconnecting from the server...")
                break

            #Send message to the server
            client_socket.sendall(message.encode("utf-8"))
            print(f"Message sent: {message}")

            #Receive response from the server
            response = client_socket.recv(1024)

            if not response:
                print("Server disconnected.")
                break

            print(f"Response from server: {response.decode('utf-8')}")

    except ConnectionRefusedError:
        print("Connection error: Server is not running.")

    except socket.timeout:
        print("Connection error: Connection timed out.")

    except OSError as error:
        print(f"Connection error: {error}")

    except KeyboardInterrupt:
        print("\nConnection interrupted by user.")

    finally:
        client_socket.close()
        print("Client socket closed.")


if __name__ == "__main__":
    start_client()

