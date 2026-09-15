#!/usr/bin/env python3
"""Check SSL certificate expiry from terminal"""
import argparse
def main():
    p = argparse.ArgumentParser(description="Check SSL certificate expiry from terminal")
    p.add_argument("--version", action="store_true")
    args = p.parse_args()
    if args.version: print("ssl-checker v0.1.0"); return
    print(f"[{__import__('datetime').datetime.now().strftime('%H:%M')}] ssl-checker ready")
    print(f"  Check SSL certificate expiry from terminal")
if __name__ == "__main__": main()
