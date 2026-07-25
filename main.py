from modules.lan_scanner import scan_connected_devices
from modules.device_management import device_management
from modules.email_analyzer import email_analyzer
from modules.ssl_audit import ssl_audit
from modules.host_analysis import host_analysis
from modules.network_report import network_report
from modules.website_analyzer import website_analyzer
from modules.port_check import check_port
from modules.subnet_calc import subnet_calc
from modules.traceroute import trace_host
from modules.reverse_dns import reverse_dns
from modules.ping_test import ping_host
from modules.nmap_scan import quick_scan, service_scan, os_scan, full_scan
from modules.ip_lookup import ip_lookup
from modules.whois_lookup import get_whois
from modules.dns import dns_lookup
from modules.network import get_public_ip, get_local_ip

from rich.console import Console
from rich.table import Table
from rich.panel import Panel

import os

console = Console()


def banner():

    banner_text = r"""
    [green]
          __                     [bold cyan]NETWORK ENGINEER[/bold cyan]
    _____/  \_____
   /   _      _   \              [bold green]SECURITY ANALYST[/bold green]
  (   (o)    (o)   )
   \      /\      /            [bold yellow]SYSTEM ADMINISTRATOR[/bold yellow]
    \____/__\____/
         /  \                    [bold white]Created By[/bold white]
        / /\ \
       /_/  \_\                  [bold yellow]Ambuj Raj[/bold yellow]
    [/green]
[bold magenta]
*************************
×     CYBER TOOLKIT     ×
×  Created By Ambuj Raj ×
*************************
[/bold magenta]
"""

    console.print(
        Panel(
            banner_text +
            "\n[bold green]Version : 1.0[/bold green]"
            "\n[bold cyan]Status  : READY[/bold cyan]"
            "\n[bold yellow]Platform: Termux[/bold yellow]",
            title="☠ CYBER TOOLKIT ☠",
            border_style="red",
            width=59
        )
    )

def public_ip():
    print("\nPublic IP:", get_public_ip())

def local_ip():
    print("\nLocal IP:", get_local_ip())

while True:
   # os.system("clear")
    banner()

    table = Table(title="[bold magenta]Menu[/bold magenta]",
                  border_style="bold magenta",
                  header_style="bold magenta"
             )

    table.add_column("Option", style="green")
    table.add_column("Function", style="green")

    table.add_column("Option", style="green")
    table.add_column("Function", style="green")

    table.add_row("1",  "Show Public IP",      "8",  "Traceroute")
    table.add_row("2",  "Show Local IP",       "9",  "Reverse DNS")
    table.add_row("3",  "DNS Lookup",          "10", "Subnet Calculator")
    table.add_row("4",  "WHOIS Lookup",        "11", "Port Connectivity")
    table.add_row("5",  "IP Geolocation",      "12", "Website Analyzer")
    table.add_row("6",  "Nmap Scanner",        "13", "Local Network Report")
    table.add_row("7",  "Ping Test",           "14", "Target Host Analysis")
    table.add_row("15", "SSL Deep Audit",      "16", "Device Management" )
    table.add_row("17", "Email Analyzer",      "18", "LAN Device Explorer")
    table.add_row("0",  "Exit",                "",   "")

    console.print(table)

    choice = input("Select Option: ")

    if choice == "1":
        public_ip()
    elif choice == "2":
        local_ip()
    elif choice == "3":
        domain = input("Enter Domain: ")
        print("\nIP:", dns_lookup(domain))
    elif choice == "4":
        domain = input("Enter Domain: ")
        print(get_whois(domain))
    elif choice == "5":
        ip = input("Enter IP: ")
        print(ip_lookup(ip))
    elif choice == "6":

         print("\n=== NMAP SCANNER ===")
         print("1. Quick Scan")
         print("2. Service Scan")
         print("3. OS Detection")
         print("4. Full Port Scan")

         nchoice = input("\nSelect Scan Type: ")
         target = input("Target IP/Host: ")

         if nchoice == "1":
            print(quick_scan(target))

         elif nchoice == "2":
            print(service_scan(target))

         elif nchoice == "3":
            print(os_scan(target))

         elif nchoice == "4":
            print(full_scan(target))

         else:
            print("Invalid Scan Type")
    elif choice == "7":
         target = input("Target IP/Host: ")
         print(ping_host(target))
    elif choice == "8":
         target = input("Target IP/Host: ")
         print(trace_host(target))

    elif choice == "9":
         ip = input("Enter IP: ")
         print(reverse_dns(ip))
    elif choice == "10":
         network = input("Enter Network (e.g. 192.168.1.10/27): ")
         print(subnet_calc(network))
    elif choice == "11":
         host = input("Host/IP: ")
         port = input("Port: ")
         print(check_port(host, port))
    elif choice == "12":
         domain = input("Enter Domain: ")
         print()
         print(website_analyzer(domain))
    elif choice == "13":
         print(network_report())
    elif choice == "14":

         target = input(
              "Enter Target IP/Host: "
             )

         print(
             host_analysis(target)
         )
    elif choice == "15":

         domain = input(
            "Enter Domain: "
         )

         print(
            ssl_audit(domain)
         )
    elif choice == "16":

         device_management()
    elif choice == "17":

         email_analyzer()

    elif choice == "18":

      while True:

         print("\n===== LAN DEVICE EXPLORER =====\n")

         print("1 Scan Connected Devices")
         print("2 Live Monitor")
         print("3 Device Dashboard")
         print("4 Saved Devices")
         print("5 Scan History")
         print("6 Export Report")
         print("0 Back")

         ch = input("\nChoice: ")

         if ch == "1":

             scan_connected_devices()

         elif ch == "0":

             break

         else:

             print("Coming Soon...")
    elif choice == "0":
       break
    else:
       console.print("[red]Invalid Option[/red]")

    input("\nPress Enter...")
