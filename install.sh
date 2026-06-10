#!/data/data/com.termux/files/usr/bin/bash

echo "================================="
echo "     CYBER TOOLKIT INSTALLER"
echo "================================="

pkg update -y
pkg upgrade -y

echo "[+] Installing Packages..."

pkg install python -y
pkg install git -y
pkg install nmap -y
pkg install whois -y
pkg install dnsutils -y
pkg install traceroute -y

echo "[+] Installing Python Modules..."

pip install --upgrade pip

pip install requests
pip install rich
pip install python-whois
pip install tabulate

echo ""
echo "================================="
echo " Installation Completed"
echo "================================="
echo ""
echo "Run:"
echo "python main.py"
