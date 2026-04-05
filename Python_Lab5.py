from socket import *
import sys

if len(sys.argv) <= 1:
    print('Usage : "python Python_Lab5.py server_ip"')
    sys.exit(2)

# create server socket
tcpSerSock = socket(AF_INET, SOCK_STREAM)

# -------- Fill in start --------
tcpSerSock.bind((sys.argv[1], 8888))
tcpSerSock.listen(5)
# -------- Fill in end --------

while True:
    print('Ready to serve...')
    tcpCliSock, addr = tcpSerSock.accept()
    print('Received a connection from:', addr)

    # -------- Fill in start --------
    message = tcpCliSock.recv(1024).decode()
    # -------- Fill in end --------

    print(message)

    try:
        url = message.split()[1]

        # -------- IGNORE EXTRA BROWSER REQUESTS --------
        if url.endswith("favicon.ico") or "." not in url:
            tcpCliSock.close()
            continue
        # ----------------------------------------------

        url = url[1:]  # remove leading /

        # split host and path
        parts = url.split("/", 1)
        hostn = parts[0]

        if len(parts) > 1:
            path = "/" + parts[1]
        else:
            path = "/"

        filetouse = hostn

        try:
            # check cache
            f = open(filetouse, "rb")
            outputdata = f.read()

            tcpCliSock.send(b"HTTP/1.0 200 OK\r\n")
            tcpCliSock.send(b"Content-Type:text/html\r\n\r\n")

            # -------- Fill in start --------
            tcpCliSock.send(outputdata)
            # -------- Fill in end --------

            print("Read from cache")

        except IOError:
            # cache miss
            # -------- Fill in start --------
            c = socket(AF_INET, SOCK_STREAM)
            # -------- Fill in end --------

            print("Connecting to:", hostn)

            # -------- Fill in start --------
            c.connect((hostn, 80))
            # -------- Fill in end --------

            request = "GET " + path + " HTTP/1.0\r\nHost: " + hostn + "\r\n\r\n"
            c.send(request.encode())

            # -------- Fill in start --------
            response = b""
            while True:
                data = c.recv(4096)
                if not data:
                    break
                response += data
            # -------- Fill in end --------

            # save to cache
            tmpFile = open(filetouse, "wb")

            # -------- Fill in start --------
            tmpFile.write(response)
            tmpFile.close()
            tcpCliSock.send(response)
            # -------- Fill in end --------

            c.close()

    except:
        print("Illegal request")

    # -------- Fill in start --------
    tcpCliSock.close()
    # -------- Fill in end --------