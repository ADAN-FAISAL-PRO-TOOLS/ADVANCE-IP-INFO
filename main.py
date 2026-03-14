import requests
import time
import sys
from colorama import Fore, init

init(autoreset=True)

banner = """
 █████╗ ██████╗  █████╗ ███╗   ██╗
██╔══██╗██╔══██╗██╔══██╗████╗  ██║
███████║██║  ██║███████║██╔██╗ ██║
██╔══██║██║  ██║██╔══██║██║╚██╗██║
██║  ██║██████╔╝██║  ██║██║ ╚████║
╚═╝  ╚═╝╚═════╝ ╚═╝  ╚═╝╚═╝  ╚═══╝
========================================
        ADAN FAISAL PRO
        IP TRACKER TOOL
========================================
"""

print(Fore.GREEN + banner)

def hacker_loading(text):
    for i in range(6):
        sys.stdout.write(Fore.GREEN + text + "." * i + "\r")
        sys.stdout.flush()
        time.sleep(0.4)
    print(Fore.GREEN + text + "..... DONE")

def get_my_ip():
    try:
        ip = requests.get("https://api.ipify.org").text
        return ip
    except:
        return None

def get_ip_location(ip):

    start = time.time()

    url = f"http://ip-api.com/json/{ip}"
    response = requests.get(url)
    data = response.json()

    if data["status"] == "success":

        results = [
            "===============================",
            "ADAN FAISAL PRO IP TRACK RESULT",
            "===============================",
            f"Target IP  : {data['query']}",
            f"Country    : {data['country']}",
            f"Region     : {data['regionName']}",
            f"City       : {data['city']}",
            f"ISP        : {data['isp']}",
            f"Latitude   : {data['lat']}",
            f"Longitude  : {data['lon']}",
            f"Map        : https://www.google.com/maps?q={data['lat']},{data['lon']}"
        ]

        end = time.time()
        results.append(f"Scan Time  : {round(end-start,2)} seconds")

        print()
        for line in results:
            print(Fore.GREEN + "[+] " + line)

        with open("ip_results.txt","a") as f:
            f.write("\n".join(results))
            f.write("\n\n")

        print(Fore.CYAN + "\nResults saved in ip_results.txt")

    else:
        print(Fore.RED + "[-] IP information not found")

while True:

    print(Fore.YELLOW + "\n1. Track Target IP")
    print("2. Detect My IP")
    print("3. Exit")

    choice = input(Fore.GREEN + "\nSelect option: ")

    if choice == "1":

        ip = input("Enter Target IP: ")

        hacker_loading("Connecting to server")
        hacker_loading("Scanning network")
        hacker_loading("Tracking IP location")

        get_ip_location(ip)

    elif choice == "2":

        myip = get_my_ip()

        if myip:
            print(Fore.GREEN + "\nYour Public IP:", myip)
            get_ip_location(myip)
        else:
            print(Fore.RED + "Unable to detect IP")

    elif choice == "3":
        print(Fore.GREEN + "\nExiting Tool...")
        break

    else:
        print(Fore.RED + "Invalid option")
