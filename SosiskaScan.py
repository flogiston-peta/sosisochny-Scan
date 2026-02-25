import socket
users_host=input("введите название хоста яндекс/авито/гугл  ").lower().strip()
if users_host=="яндекс":
    target="www.yandex.ru"
elif users_host=="гугл":
    target="www.google.com"
elif users_host=="авито":
    target="www.avito.ru"
else:
    print("неизвестный хост")
    exit()
users_ports=input("какие порты проверить? (через запятую)   ")
ports_list = [int(p) for p in users_ports.split(",")]
for port in ports_list:
    try:
        users_ports.split(",")
        sosiska=socket.socket(socket.AF_INET,socket.SOCK_STREAM)
        sosiska.settimeout(1)
        sosiska.connect((target,port))
        
        print(f"порт {port} открыт")
        sosiska.close()
    except Exception as a:
        print(f"не удалось подключиться, причина: {a}")
    finally:
        sosiska.close()   

