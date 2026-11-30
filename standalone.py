
import os
from threading import Thread
from time import sleep
import subprocess
import sys
import socket
# get ipv4 dynamically
def get_ipv4():
    # get the ipv4 address of the machine, not ipconfig, but using socket
    try:
        # get the hostname of the machine
        hostname = socket.gethostname()
        # get the ipv4 address of the machine
        ip_address = socket.gethostbyname(hostname)
    except Exception as e:
        print(f"Error getting IP address: {e}")
        # fallback to localhost
        ip_address = 'localhost'
    return ip_address

def runserver():
    os.system('py manage.py runserver 0.0.0.0:80')
    # os.system('waitress-serve --host=0.0.0.0 --port=80 inventory.wsgi:application')

def lunchchrome():
    # ensure the django server is up and running
    sleep(2)
    # get ipv4 address
    ip = get_ipv4()
    os.system(f'start chrome http://{ip}:80')
t1=Thread(target=runserver)

t2=Thread(target=lunchchrome)

t1.start()
t2.start()
