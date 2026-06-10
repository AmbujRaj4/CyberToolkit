import re
import socket
import subprocess

def email_analyzer():

    while True:

        print("\n===== EMAIL ANALYZER =====\n")

        print("1. Email Validation")
        print("2. Header Analysis")
        print("3. MX Records")
        print("4. Full Email Report")
        print("0. Back")

        choice = input("\nChoice: ")

        if choice == "1":

            email = input("Email Address: ")

            pattern = r'^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$'

            if re.match(pattern, email):
                print("\nValid Email Format")
            else:
                print("\nInvalid Email Format")

        elif choice == "2":

            print("\nPaste Email Header")
            print("End with a single line containing END\n")

            lines = []

            while True:

                line = input()

                if line == "END":
                    break

                lines.append(line)

            header = "\n".join(lines)

            print("\n===== HEADER ANALYSIS =====\n")

            from_match = re.search(r"From:(.*)", header, re.I)
            reply_match = re.search(r"Reply-To:(.*)", header, re.I)
            return_match = re.search(r"Return-Path:(.*)", header, re.I)

            if from_match:
                print("From:", from_match.group(1).strip())

            if reply_match:
                print("Reply-To:", reply_match.group(1).strip())

            if return_match:
                print("Return-Path:", return_match.group(1).strip())

            ips = re.findall(
                r'\b(?:\d{1,3}\.){3}\d{1,3}\b',
                header
            )

            if ips:

                print("\nIPs Found:")

                for ip in set(ips):
                    print(ip)

        elif choice == "3":

            domain = input("Domain: ")

            try:

                mx = subprocess.getoutput(
                    f"dig {domain} MX +short"
                )

                print("\nMX Records:\n")

                print(mx)

            except:

                print("MX Lookup Failed")

        elif choice == "4":

            email = input("Email Address: ")

            if "@" not in email:
                print("Invalid Email")
                continue

            domain = email.split("@")[1]

            print("\n===== FULL EMAIL REPORT =====\n")

            print("Email  :", email)
            print("Domain :", domain)

            try:

                ip = socket.gethostbyname(domain)

                print("Domain IP :", ip)

            except:

                print("Domain IP : Failed")

            try:

                mx = subprocess.getoutput(
                    f"dig {domain} MX +short"
                )

                print("\nMX Records:\n")
                print(mx)

            except:

                print("MX Lookup Failed")

            try:

                txt = subprocess.getoutput(
                    f"dig {domain} TXT +short"
                )

                print("\nTXT Records:\n")
                print(txt)

            except:

                pass

        elif choice == "0":

            break

        else:

            print("Invalid Choice")
