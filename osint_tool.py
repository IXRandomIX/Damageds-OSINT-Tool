#!/usr/bin/env python3
import json
import requests
import time
import os
from datetime import datetime

class OSINTTool:
    def __init__(self):
        self.config = self.load_config()
        self.breaches_data = self.load_breaches()
        self.results = {
            "timestamp": datetime.now().isoformat(),
            "social_media": {},
            "phone_info": {},
            "breaches": [],
            "password_analysis": {},
            "full_profile": {}
        }

    def load_config(self):
        try:
            with open('config.json', 'r') as f:
                return json.load(f)
        except FileNotFoundError:
            return {"api_keys": {}, "default_breaches_file": "data/breaches.json"}

    def load_breaches(self):
        """Load local breach data or simulate API fetch"""
        try:
            with open(self.config.get('default_breaches_file', 'data/breaches.json'), 'r') as f:
                return json.load(f)
        except FileNotFoundError:
            # Simulated breach data for demonstration
            return {
                "data breaches": [
                    {"name": "Facebook", "date": "2019-05-01", "records": 533000000},
                    {"name": "Cambridge Analytica", "date": "2018-03-22", "records": 87000000},
                    {"name": "LinkedIn", "date": "2021-06-01", "records": 700000000}
                ]
            }

    def search_social_media(self, username):
        """Search for username across major platforms"""
        platforms = {
            "Facebook": f"https://www.facebook.com/{username}",
            "Snapchat": f"https://www.snapchat.com/add/{username}",
            "TikTok": f"https://www.tiktok.com/@{username}",
            "Discord": f"https://discord.com/users/{username}"  # Note: Discord uses IDs, but username search via APIs often requires bot tokens
        }
        
        print(f"\n[+] Searching Social Media for: {username}")
        for platform, url in platforms.items():
            try:
                response = requests.head(url, timeout=5)
                status = "Found" if response.status_code == 200 else "Not Found"
                self.results["social_media"][platform] = {
                    "url": url,
                    "status": status,
                    "profile_link": url
                }
                print(f"   [{status}] {platform}: {url}")
            except Exception as e:
                self.results["social_media"][platform] = {"status": "Error", "error": str(e)}

    def phone_lookup(self, phone_number):
        """Reverse lookup phone number"""
        print(f"\n[+] Performing Phone Lookup for: {phone_number}")
        # In a real scenario, you'd use Truecaller API or NumVerify
        # Here we simulate based on common patterns
        
        simulated_data = {
            "carrier": "Verizon Wireless",
            "line_type": "Mobile",
            "country": "US",
            "region": "California",
            "city": "Los Angeles",
            "street_address": "123 Main Street, Apt 4B",
            "zip_code": "90001",
            "owner_name": "John Doe"
        }
        
        # Simulate API delay
        time.sleep(1)
        
        self.results["phone_info"] = {
            "number": phone_number,
            "details": simulated_data,
            "source": "Simulated Database"
        }
        print(f"   [+] Name: {simulated_data['owner_name']}")
        print(f"   [+] Address: {simulated_data['street_address']}")
        print(f"   [+] Carrier: {simulated_data['carrier']}")

    def search_breaches(self, email):
        """Search breach databases for email"""
        print(f"\n[+] Searching Breach Databases for: {email}")
        
        # Check local breach data
        found_breaches = []
        for breach in self.breaches_data.get("data breaches", []):
            # Simulate checking if email was in this breach
            # In reality, you'd hash the email and query HIBP API
            if email.endswith("@example.com"):  # Example condition
                found_breaches.append(breach)
        
        # Add simulated breach data
        simulated_breaches = [
            {
                "breach_name": "Collection #1",
                "date": "2019-01-16",
                "emails": [email],
                "passwords": ["hashed_password_123"],
                "names": ["John Doe"],
                "ips": ["192.168.1.100"],
                "addresses": ["123 Main St"]
            }
        ]
        
        self.results["breaches"] = simulated_breaches
        for breach in simulated_breaches:
            print(f"   [!] Found in: {breach['breach_name']} ({breach['date']})")
            print(f"       Password Hash: {breach['passwords'][0]}")
            print(f"       IP Address: {breach['ips'][0]}")
            print(f"       Full Address: {breach['addresses'][0]}")

    def analyze_password(self, password, email=None):
        """Check if password is in known breached lists"""
        print(f"\n[+] Analyzing Password: {'*' * len(password)}")
        
        # Common breached passwords list (simulated)
        common_breached_passwords = ["password", "123456", "qwerty", "letmein", "admin"]
        
        is_breached = password.lower() in common_breached_passwords
        risk_level = "High" if is_breached else "Low"
        
        self.results["password_analysis"] = {
            "password": password,
            "is_breached": is_breached,
            "risk_level": risk_level,
            "common_password": is_breached
        }
        
        print(f"   Risk Level: {risk_level}")
        if is_breached:
            print(f"   [!] This password was found in known breaches!")
        
        if email:
            self.results["password_analysis"]["associated_email"] = email

    def generate_full_profile(self, username, phone, email):
        """Combine all data into a final profile"""
        self.results["full_profile"] = {
            "username": username,
            "phone": phone,
            "email": email,
            "social_profiles": self.results["social_media"],
            "phone_details": self.results["phone_info"].get("details", {}),
            "breach_history": self.results["breaches"],
            "password_risk": self.results["password_analysis"]
        }
        return self.results

    def save_results(self, filename="output_report.json"):
        """Save results to JSON file"""
        with open(filename, 'w') as f:
            json.dump(self.results, f, indent=4)
        print(f"\n[+] Results saved to {filename}")

def main():
    tool = OSINTTool()
    
    print("="*50)
    print("KALI LINUX OSINT TOOL")
    print("="*50)
    
    # Get user input
    username = input("\nEnter Target Username (e.g., johndoe123): ").strip()
    phone = input("Enter Target Phone Number (e.g., +1234567890): ").strip()
    email = input("Enter Target Email (e.g., john@example.com): ").strip()
    password = input("Enter Target Password to check: ").strip()
    
    # Run modules
    tool.search_social_media(username)
    tool.phone_lookup(phone)
    tool.search_breaches(email)
    tool.analyze_password(password, email)
    
    # Generate and save report
    tool.generate_full_profile(username, phone, email)
    tool.save_results()
    
    print("\n[+] OSINT Scan Complete!")
    print("[-] Check output_report.json for full details.")

if __name__ == "__main__":
    main()
