#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import os
import sys
import time
import nmap
from colorama import Fore, Style, init

# Safe import for GenAI so the script never crashes on startup
try:
    from google import genai
    GENAI_AVAILABLE = True
except ImportError:
    GENAI_AVAILABLE = False

init(autoreset=True)

"""
========================================================================================
    Tool Name   : Python Nmap CLI Scanner (Nmapix)
    Author      : abhihack12
    Created On  : 2026
    Description : An advanced, automated command-line Python wrapper designed for 
                  streamlining network discovery, port scanning, and host enumeration 
                  using python-nmap library with custom ASCII banners.
========================================================================================
"""

def start_banner():
    print(Fore.YELLOW + Style.BRIGHT + r"""
      o O ______________________
 _[]_|______________________N
|  O O O O      O O O O    \
+--(@)(@)------(@)(@)-------'
""")

def banner_v1():
    print(Style.BRIGHT + Fore.CYAN + r"""       _.---._    /\\
    ./'       "--`\//
  ./              o \          .-----.
 /./\  )______   \__ \        (Nmapix)
./  / /\ \   | \ \  \ \       /`-----'
   / /  \ \  | |\ \  \7--- ooo ooo ooo ooo ooo ooo
""")

# Startup sequence with your original elephant/start banner
os.system("clear")
start_banner()
print(Fore.BLUE + Style.BRIGHT + "Nmapix starting in 5 seconds please wait............") 
time.sleep(5)

# Safe KeyboardInterrupt handling for the entire script loop
try:
    while True:
        os.system("clear")
        
        print(Style.BRIGHT + Fore.RED + "=[ Python Nmap Security Framework (Nmapix) ]")
        print(Style.BRIGHT + Fore.YELLOW + "+ -- --=[ Version: 1.0.1-stable (python-nmap) ]")
        print(Style.BRIGHT + Fore.YELLOW + "+ -- --=[ Author: abhihack12 ]\n")

        banner_v1()

        print(Style.BRIGHT + Fore.GREEN + '[!] Startup Tip: "A scanner a day keeps bugs away."\n')
        print(Fore.GREEN + " [1] " + Fore.WHITE + "SYN Stealth Scan (-sS)") 
        print(Fore.GREEN + " [2] " + Fore.WHITE + "Service & Version Detection (-sV)")
        print(Fore.GREEN + " [3] " + Fore.WHITE + "OS Detection (-O)") 
        print(Fore.GREEN + " [4] " + Fore.WHITE + "UDP Port Scan (-sU) / Aggressive Scan (-A)")
        print(Fore.GREEN + " [5] " + Fore.WHITE + "Custom Command ")
        print(Fore.GREEN + " [6] " + Fore.WHITE + "Help / Guide")
        print(Fore.GREEN + " [7] " + Fore.WHITE + "Support / Contact")
        print(Fore.GREEN + " [8] " + Fore.WHITE + "Get AI help") 
        print(Fore.GREEN + " [9] " + Fore.WHITE + "Bypass firewall" )
        print(Fore.RED + " [0] " + Fore.WHITE + "Exit") 

        choice = input(Fore.BLUE + Style.DIM + " [+] Enter your input : ").strip()

        if choice == '1':
            print(Fore.RED + r"""
               __      
         o-''-..._.l__.-'-
          (_(.-'    \--.
        """) 
            print(Fore.YELLOW + "\n[*] Selected: SYN Stealth Scan (-sS)")
            target_ip = input(Fore.GREEN + Style.BRIGHT + " [+] Enter target IP to scan: ").strip()
            if not target_ip:
                print(Fore.RED + "[-] IP address cannot be empty!")
                input(Fore.YELLOW + "\n[Return to main menu, press enter...]")
                continue

            print(Fore.CYAN + f"\n[*] Running SYN Stealth Scan on {target_ip}...")
            print(Fore.YELLOW + "[*] Please wait, this might take a few moments...\n")
            
            try:
                nm = nmap.PortScanner()
                nm.scan(target_ip, arguments='-sS -Pn')
                
                if not nm.all_hosts():
                    print(Fore.RED + "[-] No hosts found or scan blocked.")
                else:
                    for host in nm.all_hosts():
                        print(Fore.GREEN + f"\n[+] Host : {host} ({nm[host].hostname()})")
                        print(Fore.GREEN + f"[+] State : {nm[host].state()}")
                        
                        for proto in nm[host].all_protocols():
                            print(Fore.CYAN + f"\n--- Protocol : {proto} ---")
                            
                            ports = nm[host][proto].keys()
                            for port in sorted(ports):
                                state = nm[host][proto][port]['state']
                                service = nm[host][proto][port]['name']
                                print(Fore.WHITE + f"    Port: {port}\tState: {state}\tService: {service}")
            except Exception as e:
                print(Fore.RED + f"[-] Error running scan: {e}")

        elif choice == '2':
            print(Fore.RED + r"""
               * ___  __._
         _________ /    \________
        [______________________]
         \oo      oo      oo  /
          ~~~~~~~~~~
        """) 
            print(Fore.YELLOW + "\n[*] Service & Version Detection selected...")
            target_ip = input(Fore.GREEN + Style.BRIGHT + " [+] Enter target IP to scan: ").strip()
            if not target_ip:
                print(Fore.RED + "[-] IP address cannot be empty!")
                input(Fore.YELLOW + "\n[Return to main menu, press enter...]")
                continue

            try:
                nm = nmap.PortScanner()
                nm.scan(target_ip, arguments='-O -sV -Pn')
                
                if not nm.all_hosts():
                    print(Fore.RED + "[-] No hosts found.")
                else:
                    for host in nm.all_hosts():
                        print(Fore.GREEN + f"\n[+] Host : {host} ({nm[host].hostname()})")
                        print(Fore.GREEN + f"[+] State : {nm[host].state()}")
                        
                        for proto in nm[host].all_protocols():
                            print(Fore.CYAN + f"\n--- Protocol : {proto} ---")
                            
                            ports = nm[host][proto].keys()
                            for port in sorted(ports):
                                state = nm[host][proto][port]['state']
                                service = nm[host][proto][port]['name']
                                print(Fore.WHITE + f"    Port: {port}\tState: {state}\tService: {service}")
            except Exception as e:
                print(Fore.RED + f"[-] Error running scan: {e}")

        elif choice == '3':
            print(Fore.RED + r"""
                      /\
                 /  \
                / /\ \
               / /  \ \
              / /    \ \
         ____/ /      \ \____
        |___________________|
              \ \    / /
               \ \  / /
        """)
            print(Fore.YELLOW + "\n[*] OS Detection selected...")
            target_ip = input(Fore.GREEN + Style.BRIGHT + " [+] Enter target IP to scan: ").strip()
            if not target_ip:
                print(Fore.RED + "[-] IP address cannot be empty!")
                input(Fore.YELLOW + "\n[Return to main menu, press enter...]")
                continue

            try:
                nm = nmap.PortScanner()
                nm.scan(target_ip, arguments='-O -Pn')
                
                if not nm.all_hosts():
                    print(Fore.RED + "[-] No hosts found.")
                else:
                    for host in nm.all_hosts():
                        print(Fore.GREEN + f"\n[+] Host : {host} ({nm[host].hostname()})")
                        print(Fore.GREEN + f"[+] State : {nm[host].state()}")
                        
                        for proto in nm[host].all_protocols():
                            print(Fore.CYAN + f"\n--- Protocol : {proto} ---")
                            
                            ports = nm[host][proto].keys()
                            for port in sorted(ports):
                                state = nm[host][proto][port]['state']
                                service = nm[host][proto][port]['name']
                                print(Fore.WHITE + f"    Port: {port}\tState: {state}\tService: {service}")
            except Exception as e:
                print(Fore.RED + f"[-] Error running scan: {e}")

        elif choice == '4':
            print(Fore.GREEN + r"""
                  __
             |  |
           __v  v__
          /   __   \
         ____/___|  |___\____
        /____________________\
             / /      \ \
        """)
            print(Fore.YELLOW + "\n[*] UDP Port Scan selected...")
            target_ip = input(Fore.GREEN + Style.BRIGHT + " [+] Enter target IP to scan: ").strip()
            if not target_ip:
                print(Fore.RED + "[-] IP address cannot be empty!")
                input(Fore.YELLOW + "\n[Return to main menu, press enter...]")
                continue

            try:
                nm = nmap.PortScanner()
                nm.scan(target_ip, arguments='-sU -Pn')
                
                if not nm.all_hosts():
                    print(Fore.RED + "[-] No hosts found.")
                else:
                    for host in nm.all_hosts():
                        print(Fore.GREEN + f"\n[+] Host : {host} ({nm[host].hostname()})")
                        print(Fore.GREEN + f"[+] State : {nm[host].state()}")
                        
                        for proto in nm[host].all_protocols():
                            print(Fore.CYAN + f"\n--- Protocol : {proto} ---")
                            
                            ports = nm[host][proto].keys()
                            for port in sorted(ports):
                                state = nm[host][proto][port]['state']
                                service = nm[host][proto][port]['name']
                                print(Fore.WHITE + f"    Port: {port}\tState: {state}\tService: {service}")
            except Exception as e:
                print(Fore.RED + f"[-] Error running scan: {e}")

        elif choice == '5':
            print(Fore.CYAN + r"""
                     |
                _|_
              __|___|__
             /         \
        ~~~~~~~~~~~~~~~~~~~~~~~~
        """) 
            print(Fore.YELLOW + "\n[*] Custom Arguments Scan selected...")
            target_ip = input(Fore.GREEN + Style.BRIGHT + " [+] Enter target IP to scan: ").strip()
            custom_flags = input(Fore.GREEN + Style.BRIGHT + " [+] Enter custom flags (e.g., -p 80,443 -T4): ").strip()
            
            if not target_ip:
                print(Fore.RED + "[-] IP address cannot be empty!")
                input(Fore.YELLOW + "\n[Return to main menu, press enter...]")
                continue

            try:
                nm = nmap.PortScanner()
                arguments = f"{custom_flags} -Pn"
                print(Fore.CYAN + f"\n[*] Running custom scan with arguments: {arguments}\n")
                nm.scan(target_ip, arguments=arguments)
                
                if not nm.all_hosts():
                    print(Fore.RED + "[-] No hosts found.")
                else:
                    for host in nm.all_hosts():
                        print(Fore.GREEN + f"\n[+] Host : {host} ({nm[host].hostname()})")
                        print(Fore.GREEN + f"[+] State : {nm[host].state()}")
                        
                        for proto in nm[host].all_protocols():
                            print(Fore.CYAN + f"\n--- Protocol : {proto} ---")
                            
                            ports = nm[host][proto].keys()
                            for port in sorted(ports):
                                state = nm[host][proto][port]['state']
                                service = nm[host][proto][port]['name']
                                print(Fore.WHITE + f"    Port: {port}\tState: {state}\tService: {service}")
            except Exception as e:
                print(Fore.RED + f"[-] Error running custom scan: {e}")

        elif choice == '6':
            print(Fore.CYAN + "\n" + "="*50)
            print(Fore.GREEN + " [?] Nmapix Help & Guide:")
            print(Fore.WHITE + "  - Options [1] to [5] use python-nmap library.")
            print(Fore.WHITE + "  - Legal Notice: Use only for authorized security testing.")
            print(Fore.CYAN + "="*50 + "\n")

        elif choice == '7':
            print(Fore.CYAN + "\n" + "="*50)
            print(Fore.YELLOW + " [!] Support & Contact Info:")
            print(Fore.WHITE + "  - Tool Name   : Nmapix (Python Nmap CLI Wrapper)")
            print(Fore.WHITE + "  - Author      : abhihack12")
            print(Fore.WHITE + "  - Version     : 1.0.1-stable")
            print(Fore.CYAN + "="*50 + "\n")

        elif choice == '8':
            if not GENAI_AVAILABLE:
                print(Fore.RED + "[-] Error: 'google-genai' library failed to load.")
            else:
                print(Fore.CYAN + "\n" + "="*50)
                print(Fore.MAGENTA + " [🤖] AI Help & Assistant Support:")
                print(Fore.WHITE + "  - Integrated with Gemini AI concepts.")
                print(Fore.CYAN + r"""  
                  [=======]
                   |     |
                  _|_____|_
                 / |     | \
                /  |     |  \
               |___|_____|___|
                 | |     | |
                 |_|     |_|
                ( _ )   ( _ )
            """) 
                print(Fore.CYAN + "\n" + "="*50)
                
                try:
                    key_path = input(Fore.GREEN + " [+] Enter path to your API key file: ").strip()
                    if os.path.exists(key_path):
                        with open(key_path, "r", encoding="utf-8") as f:
                            user_api_key = f.read().strip()
                        if user_api_key:
                            client = genai.Client(api_key=user_api_key)
                            print(Fore.YELLOW + "\n[*] API Key loaded! Type 'exit' to quit.\n")
                            while True:
                                user_prompt = input(Fore.CYAN + " Ask AI ➜ ")
                                if user_prompt.lower() == 'exit':
                                    break
                                if user_prompt.strip():
                                    response = client.models.generate_content(
                                        model='gemini-2.5-flash',
                                        contents=user_prompt,
                                    )
                                    print(Fore.GREEN + "\n[Gemini AI Answer]:\n" + Fore.WHITE + response.text + "\n")
                    else:
                        print(Fore.RED + "[-] File not exists")
                except Exception as e:
                    print(Fore.RED + f"[-] Error: {e}")

        elif choice == '9':
            print(Fore.RED + r"""
           (    ,
         )  ) (
        (  (   ) )
         )  ) ( (
       _(___(_()_
      (_          _)
        |        |
        |________|
       🔥 [ FIREWALL BYPASS RECON ] 🔥
""")
            print(Fore.YELLOW + "\n[*] Selected: Firewall Bypass Techniques Scan")
            target_ip = input(Fore.GREEN + Style.BRIGHT + " [+] Enter target IP to scan: ").strip()
            
            if not target_ip:
                print(Fore.RED + "[-] IP address cannot be empty!")
                input(Fore.YELLOW + "\n[Return to main menu, press enter...]")
                continue

            print(Fore.CYAN + "\n[1] Fragment Packets (-f)\n[2] Decoy Scan (-D RND:10)\n[3] Source Port Spoofing (-g 53)")
            bypass_choice = input(Fore.GREEN + " [+] Select bypass method: ").strip()
            
            arguments = "-sS -Pn"
            if bypass_choice == '1':
                arguments = "-sS -f -Pn"
            elif bypass_choice == '2':
                arguments = "-sS -D RND:10 -Pn"
            elif bypass_choice == '3':
                arguments = "-sS -g 53 -Pn"

            print(Fore.YELLOW + f"\n[*] Running bypass scan on {target_ip} with arguments: {arguments}...\n")

            try:
                nm = nmap.PortScanner()
                nm.scan(target_ip, arguments=arguments)
                
                if not nm.all_hosts():
                    print(Fore.RED + "[-] No hosts found or firewall blocked the scan.")
                else:
                    for host in nm.all_hosts():
                        print(Fore.GREEN + f"\n[+] Host : {host} ({nm[host].hostname()})")
                        print(Fore.GREEN + f"[+] State : {nm[host].state()}")
                        
                        for proto in nm[host].all_protocols():
                            print(Fore.CYAN + f"\n--- Protocol : {proto} ---")
                            
                            ports = nm[host][proto].keys()
                            for port in sorted(ports):
                                state = nm[host][proto][port]['state']
                                service = nm[host][proto][port]['name']
                                print(Fore.WHITE + f"    Port: {port}\tState: {state}\tService: {service}")

            except Exception as e:
                print(Fore.RED + f"[-] Error running scan: {e}")

        elif choice == '0':
            print(Fore.MAGENTA + "\nExiting... thanks for using Nmapix.") 
            break

        else:
            print(Fore.RED + "[-] Invalid Choice! Please select between 0 to 9.")

        input(Fore.YELLOW + "\n[Return to main menu, press enter...]")

except KeyboardInterrupt:
    print(Fore.MAGENTA + "\n\n[!] Program interrupted by user (Ctrl+C). Exiting safely... Goodbye! 🚀" + Style.RESET_ALL)
    sys.exit(0)
