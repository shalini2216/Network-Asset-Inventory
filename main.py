#!/usr/bin/env python3
"""
Main Executable Entry Point
Secure Network Asset Inventory & System Information Scanner
Cyber Security & Ethical Hacking Internship - Task 1
"""

import sys
from scanner.cli import (
    parse_cli_args,
    interactive_menu,
    print_banner,
    display_system_info,
    display_network_info,
    display_interfaces_table,
    display_active_ports,
    run_full_scan_and_export
)

def main():
    args = parse_cli_args()

    # If no specific flags provided, launch interactive menu
    if not (args.all or args.system or args.network or args.interfaces or args.ports or args.export):
        interactive_menu()
        return

    if not args.quiet:
        print_banner()

    if args.system:
        display_system_info()
    if args.network:
        display_network_info()
    if args.interfaces:
        display_interfaces_table()
    if args.ports:
        display_active_ports()
    if args.all:
        display_system_info()
        display_network_info()
        display_interfaces_table()

    if args.export:
        run_full_scan_and_export(output_dir=args.output, export_formats=args.export)

if __name__ == "__main__":
    main()
