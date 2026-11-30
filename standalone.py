
import os
from threading import Thread
from time import sleep
import subprocess
import sys
# get ipv4 dynamically
def get_ipv4():
    try:
        # Use the 'ipconfig' command to get network configuration details
        output = subprocess.check_output("ipconfig", shell=True, text=True)
        # Split the output into lines
        lines = output.splitlines()
        for line in lines:
            # Look for the line containing "IPv4 Address"
            if "IPv4 Address" in line:
                # Extract the IP address from the line
                ip_address = line.split(":")[-1].strip()
                return ip_address
    except Exception as e:
        print(f"Error retrieving IPv4 address: {e}")
    return "localhost"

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
