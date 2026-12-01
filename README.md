# LAN Shutdown CLI

For your own authorized computers on a trusted private network. Requires SSH authentication and host shutdown permissions. No scanning or credential guessing.

## Windows host
Enable OpenSSH Server in Optional Features, start sshd, and permit SSH only on your trusted private network. Find your IPv4 address using `ipconfig`.

## Debian / Ubuntu / Kali host
Install `openssh-server` using apt, start the SSH service with `sudo systemctl start ssh`, and use `hostname -I` to find the host address.

## Android / Termux
```sh
pkg install python openssh git
git clone https://github.com/hanan-kzzz/Shutdown-.git
cd Shutdown-
python controller.py
```
Enter your host IP and authorized SSH username. Verify the SSH host fingerprint before accepting it. Check connection first. Save work before requesting shutdown or restart. Shutdown requests use a one-minute delay. SSH and operating-system permissions remain required. Do not expose SSH to the public internet.

Not yet tested on physical Windows or Linux hosts.
