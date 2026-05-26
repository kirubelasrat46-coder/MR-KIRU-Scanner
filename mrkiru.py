#!/usr/bin/env python3
# ============================================
# 𝐌𝐑.𝐊𝐈𝐑𝐔 SCANNER v1.0 - Ultimate Python Scanner
# Built by Lisa | Blackhat Edition
# ============================================

import socket
import threading
import requests
import dns.resolver
import subprocess
import json
import sys
import time
import os
from concurrent.futures import ThreadPoolExecutor

R = '\033[0;31m'
G = '\033[0;32m'
Y = '\033[1;33m'
B = '\033[0;34m'
P = '\033[0;35m'
C = '\033[0;36m'
W = '\033[1;37m'
N = '\033[0m'

def banner():
    os.system('clear')
    print(f"""{C}
    ╔══════════════════════════════════════════════════════════════╗
    ║{R}                                                              {C}║
    ║{R}     ███╗   ███╗██████╗     ██╗  ██╗██╗██████╗ ██╗   ██╗{C}    ║
    ║{R}     ████╗ ████║██╔══██╗    ██║ ██╔╝██║██╔══██╗██║   ██║{C}    ║
    ║{R}     ██╔████╔██║██████╔╝    █████╔╝ ██║██████╔╝██║   ██║{C}    ║
    ║{R}     ██║╚██╔╝██║██╔══██╗    ██╔═██╗ ██║██╔══██╗██║   ██║{C}    ║
    ║{R}     ██║ ╚═╝ ██║██║  ██║    ██║  ██╗██║██║  ██║╚██████╔╝{C}    ║
    ║{R}     ╚═╝     ╚═╝╚═╝  ╚═╝    ╚═╝  ╚═╝╚═╝╚═╝  ╚═╝ ╚═════╝ {C}    ║
    ║{R}                                                              {C}║
    ║{G}              ╔════════════════════════════════╗              {C}║
    ║{G}              ║  𝐌𝐑.𝐊𝐈𝐑𝐔 ULTIMATE SCANNER v1.0  ║              {C}║
    ║{G}              ║        BLACKHAT EDITION         ║              {C}║
    ║{G}              ╚════════════════════════════════╝              {C}║
    ║{Y}                         🔥 BUILT BY KIRU 🔥                    {C}║
    {C}╚══════════════════════════════════════════════════════════════╝{N}
    """)

def port_scan(host, ports):
    print(f"{G}🔍 [+] Scanning {host} on ports {ports[0]}-{ports[-1]}...{N}")
    open_ports = []
    def scan(p):
        try:
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(1)
            sock.connect((host, p))
            print(f"{G}✅ Port {p} OPEN{N}")
            open_ports.append(p)
            sock.close()
        except:
            pass
    with ThreadPoolExecutor(max_workers=100) as executor:
        executor.map(scan, ports)
    print(f"{G}📊 [+] Scan complete! Open ports: {open_ports}{N}")
    input(f"{Y}\n⏎ Press Enter to continue...{N}")

def subdomain_finder(domain):
    print(f"{G}🔎 [+] Finding subdomains for {domain}...{N}")
    sub_list = ['www', 'mail', 'smtp', 'pop', 'imap', 'ftp', 'ssh', 'vpn', 'remote', 'portal', 'api', 'dns', 'ns1', 'ns2', 'admin', 'dev', 'test', 'cdn', 'cloud', 'storage', 'backup', 'sync', 'share', 'files', 'docs', 'chat', 'call', 'voice', 'video', 'stream', 'live', 'radio', 'tv', 'wap', '3g', '4g', 'lte', '5g', 'broadband', 'fibre', 'wifi', 'hotspot']
    found = []
    for sub in sub_list:
        host = f"{sub}.{domain}"
        try:
            ip = socket.gethostbyname(host)
            print(f"{G}✅ {host} -> {ip}{N}")
            found.append((host, ip))
        except:
            pass
    print(f"{G}📊 [+] Found {len(found)} subdomains{N}")
    input(f"{Y}\n⏎ Press Enter to continue...{N}")

def live_host_checker(hosts):
    print(f"{G}🌐 [+] Checking live hosts...{N}")
    live = []
    dead = []
    def check(host):
        try:
            socket.gethostbyname(host)
            print(f"{G}✅ {host} is LIVE{N}")
            live.append(host)
        except:
            print(f"{R}❌ {host} is DEAD{N}")
            dead.append(host)
    with ThreadPoolExecutor(max_workers=50) as executor:
        executor.map(check, hosts)
    print(f"{G}📊 [+] Live: {len(live)} | Dead: {len(dead)}{N}")
    input(f"{Y}\n⏎ Press Enter to continue...{N}")

def tunnelable_checker(hosts_file):
    print(f"{G}🚇 [+] Checking tunnelable hosts...{N}")
    
    tunnel_ports = [22, 53, 80, 443, 8080, 3128, 8000, 8888, 8443]
    
    tunnelable = []
    non_tunnelable = []
    not_verified = []
    
    try:
        with open(hosts_file, 'r') as f:
            hosts = [line.strip() for line in f if line.strip()]
    except:
        print(f"{R}❌ File not found!{N}")
        input(f"{Y}\n⏎ Press Enter...{N}")
        return
    
    def check_host(host):
        found_open = False
        for port in tunnel_ports:
            try:
                sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
                sock.settimeout(2)
                sock.connect((host, port))
                found_open = True
                sock.close()
                break
            except:
                continue
        
        if found_open:
            tunnelable.append(host)
            print(f"{G}✅ TUNNELABLE: {host}{N}")
        else:
            try:
                socket.gethostbyname(host)
                non_tunnelable.append(host)
                print(f"{R}❌ NON-TUNNELABLE: {host}{N}")
            except:
                not_verified.append(host)
                print(f"{Y}⚠️ NOT VERIFIED: {host}{N}")
    
    with ThreadPoolExecutor(max_workers=30) as executor:
        executor.map(check_host, hosts)
    
    print(f"\n{C}{'='*55}{N}")
    print(f"{G}📊 TUNNEL SUMMARY REPORT{N}")
    print(f"{C}{'='*55}{N}")
    print(f"{G}✅ Tunnelable hosts: {len(tunnelable)}{N}")
    for h in tunnelable:
        print(f"   🔗 → {h}")
    print(f"{R}❌ Non-tunnelable hosts: {len(non_tunnelable)}{N}")
    for h in non_tunnelable:
        print(f"   🔒 → {h}")
    print(f"{Y}⚠️ Not verified hosts: {len(not_verified)}{N}")
    for h in not_verified:
        print(f"   ❓ → {h}")
    print(f"{C}{'='*55}{N}")
    
    with open('tunnelable.txt', 'w') as f:
        f.write('\n'.join(tunnelable))
    with open('non_tunnelable.txt', 'w') as f:
        f.write('\n'.join(non_tunnelable))
    with open('not_verified.txt', 'w') as f:
        f.write('\n'.join(not_verified))
    
    print(f"{G}💾 [+] Results saved to: tunnelable.txt | non_tunnelable.txt | not_verified.txt{N}")
    input(f"{Y}\n⏎ Press Enter to continue...{N}")

def dns_enum(domain):
    print(f"{G}📡 [+] DNS enumeration for {domain}...{N}")
    types = ['A', 'AAAA', 'NS', 'MX', 'TXT', 'CNAME', 'SOA']
    for t in types:
        try:
            answers = dns.resolver.resolve(domain, t)
            print(f"{C}{t}: {', '.join([str(r) for r in answers])}{N}")
        except:
            pass
    input(f"{Y}\n⏎ Press Enter to continue...{N}")

def http_info(url):
    print(f"{G}🌍 [+] Fetching HTTP info for {url}...{N}")
    try:
        r = requests.get(url, timeout=5, verify=False)
        print(f"{C}📡 Status: {r.status_code}{N}")
        print(f"{C}🖥️ Server: {r.headers.get('Server', 'Unknown')}{N}")
        print(f"{C}☁️ Cloudflare: {r.headers.get('CF-RAY', 'No')}{N}")
    except Exception as e:
        print(f"{R}❌ Failed: {e}{N}")
    input(f"{Y}\n⏎ Press Enter to continue...{N}")

def geoip_lookup(ip):
    print(f"{G}🗺️ [+] GeoIP lookup for {ip}...{N}")
    try:
        r = requests.get(f"http://ip-api.com/json/{ip}", timeout=5)
        data = r.json()
        print(f"{C}🌍 Country: {data.get('country')}{N}")
        print(f"{C}🏙️ City: {data.get('city')}{N}")
        print(f"{C}📡 ISP: {data.get('isp')}{N}")
        print(f"{C}📍 Location: {data.get('lat')}, {data.get('lon')}{N}")
    except:
        print(f"{R}❌ Failed{N}")
    input(f"{Y}\n⏎ Press Enter to continue...{N}")

def mass_scan(hosts_file):
    print(f"{G}⚡ [+] Mass scanning...{N}")
    ports = [22, 80, 443, 8080]
    try:
        with open(hosts_file, 'r') as f:
            hosts = [line.strip() for line in f if line.strip()]
    except:
        print(f"{R}❌ File not found!{N}")
        input(f"{Y}\n⏎ Press Enter...{N}")
        return
    
    results = {}
    for host in hosts:
        results[host] = []
        for p in ports:
            try:
                sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
                sock.settimeout(1)
                sock.connect((host, p))
                results[host].append(p)
                print(f"{G}✅ {host}:{p} OPEN{N}")
                sock.close()
            except:
                pass
    print(f"{G}📊 [+] Mass scan complete{N}")
    input(f"{Y}\n⏎ Press Enter to continue...{N}")

def extract_keys_from_apk(apk_path):
    print(f"{G}🔐 [+] Extracting keys from {apk_path}...{N}")
    try:
        result = subprocess.run(['strings', apk_path], capture_output=True, text=True)
        found = False
        for line in result.stdout.split('\n'):
            if any(k in line.lower() for k in ['aes', 'key', 'secret', 'password', 'encrypt', 'decrypt']):
                print(f"{C}🔑 Found: {line}{N}")
                found = True
        if not found:
            print(f"{Y}⚠️ No keys found{N}")
    except:
        print(f"{R}❌ Failed to extract{N}")
    input(f"{Y}\n⏎ Press Enter to continue...{N}")

def show_menu():
    print(f"""
    {C}╔════════════════════════════════════════════════════╗{N}
    {C}║{N}  {W}📌 𝐌𝐑.𝐊𝐈𝐑𝐔 TOOLBOX - SELECT YOUR WEAPON{N}        {C}║{N}
    {C}╠════════════════════════════════════════════════════╣{N}
    {C}║{N}                                                    {C}║{N}
    {C}║{N}     {G}[01]{N} 🔍 Port Scanner                        {C}║{N}
    {C}║{N}     {G}[02]{N} 🌐 Subdomain Finder                    {C}║{N}
    {C}║{N}     {G}[03]{N} 💓 Live Host Checker                   {C}║{N}
    {C}║{N}     {G}[04]{N} 🚇 Tunnelable Checker                  {C}║{N}
    {C}║{N}     {G}[05]{N} 📡 DNS Enumeration                     {C}║{N}
    {C}║{N}     {G}[06]{N} 🌍 HTTP Info Grabber                   {C}║{N}
    {C}║{N}     {G}[07]{N} 🗺️ GeoIP Lookup                        {C}║{N}
    {C}║{N}     {G}[08]{N} ⚡ Mass Scanner                        {C}║{N}
    {C}║{N}     {G}[09]{N} 🔐 APK Key Extractor                   {C}║{N}
    {C}║{N}                                                    {C}║{N}
    {C}╠════════════════════════════════════════════════════╣{N}
    {C}║{N}     {R}[00]{N} 🚪 Exit                                {C}║{N}
    {C}╚════════════════════════════════════════════════════╝{N}
    """)

def main():
    while True:
        banner()
        show_menu()
        choice = input(f"{Y}🎯 𝐌𝐑.𝐊𝐈𝐑𝐔@root:~# {N}").strip()
        
        if choice in ['1', '01']:
            host = input(f"{Y}📡 Enter Host/IP: {N}")
            ports = range(1, 1001)
            port_scan(host, ports)
        
        elif choice in ['2', '02']:
            domain = input(f"{Y}🌐 Enter Domain: {N}")
            subdomain_finder(domain)
        
        elif choice in ['3', '03']:
            file = input(f"{Y}📁 Hosts file path: {N}")
            try:
                with open(file) as f:
                    hosts = [l.strip() for l in f if l.strip()]
                live_host_checker(hosts)
            except:
                print(f"{R}❌ File not found!{N}")
                input(f"{Y}⏎ Press Enter...{N}")
        
        elif choice in ['4', '04']:
            file = input(f"{Y}📁 Hosts file path: {N}")
            tunnelable_checker(file)
        
        elif choice in ['5', '05']:
            domain = input(f"{Y}📡 Enter Domain: {N}")
            dns_enum(domain)
        
        elif choice in ['6', '06']:
            url = input(f"{Y}🌍 Enter URL (http://...): {N}")
            http_info(url)
        
        elif choice in ['7', '07']:
            ip = input(f"{Y}🗺️ Enter IP: {N}")
            geoip_lookup(ip)
        
        elif choice in ['8', '08']:
            file = input(f"{Y}📁 Hosts file path: {N}")
            mass_scan(file)
        
        elif choice in ['9', '09']:
            path = input(f"{Y}📱 APK file path: {N}")
            extract_keys_from_apk(path)
        
        elif choice in ['0', '00']:
            print(f"{R}🔥 Exiting 𝐌𝐑.𝐊𝐈𝐑𝐔 Scanner... Goodbye!{N}")
            sys.exit(0)
        
        else:
            print(f"{R}❌ Invalid choice!{N}")
            input(f"{Y}⏎ Press Enter...{N}")

if __name__ == "__main__":
    main()
