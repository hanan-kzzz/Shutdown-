import subprocess
import ipaddress
import re

def main():
    print("LAN SHUTDOWN CLI")
    host = input("Host IP: ").strip()
    try:
        address = ipaddress.ip_address(host)
        if not address.is_private or address.version != 4:
            raise ValueError()
    except ValueError:
        print("Enter a private IPv4 address.")
        return
    username = input("SSH username: ").strip()
    if not re.fullmatch(r"[a-zA-Z0-9_][a-zA-Z0-9_.-]*", username):
        print("Invalid username.")
        return
    os_type = input("1. Windows / 2. Linux: ")
    if os_type not in ("1", "2"):
        return
    choice = input("1. Check connection / 2. Shutdown / 3. Restart / 4. Exit: ")
    if choice == "1":
        command = "hostname"
    elif choice in ("2", "3"):
        if input("Confirm this is your authorized computer and work is saved (yes/no): ").lower() != "yes":
            return
        if os_type == "1":
            command = "shutdown /s /t 60" if choice == "2" else "shutdown /r /t 60"
        else:
            command = "sudo shutdown -h +1" if choice == "2" else "sudo shutdown -r +1"
    else:
        return
    subprocess.run(["ssh", "-t", "-o", "ConnectTimeout=10", f"{username}@{host}", command])

if __name__ == "__main__":
    main()
