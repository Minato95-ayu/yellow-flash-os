# -*- coding: utf-8 -*-
with open(r'd:\yellow-flash\scripts\assemble_yellow_flash.py', 'r', encoding='utf-8') as f:
    text = f.read()

import re
old_menu_pattern = re.compile(r'    # 5\.5\. /bin/flash-menu[\s\S]*?read -r DUMMY\s+done\s+"""\)\.encode\(\'utf-8\'\), 0o100755, 0, 0\)', re.DOTALL)

clean_menu = r'''    # 5.5. /bin/flash-menu (Interactive BlackArch / Cyberpunk Terminal TUI)
    custom_files["bin/flash-menu"] = (r"""#!/bin/sh
# Yellow-Flash OS: BlackArch / Cyberpunk Interactive Tactical Console
# Minato Namikaze Edition - 100% Volatile RAM Execution

while true; do
    clear
    printf "\033[1;33m"
    echo "================================================================================"
    echo " [>>= FLASH =►]  Y E L L O W - F L A S H   O S  //  H I R A I S H I N  [◄= FLASH =<<]"
    echo "         Minato Namikaze Edition - 100% Amnesic Volatile RAM - AAYU Core        "
    echo "================================================================================"
    printf "\033[0m"
    
    HOSTNAME_VAL=$(hostname 2>/dev/null || echo "yellow-flash")
    UPTIME_VAL=$(cut -d' ' -f1 /proc/uptime 2>/dev/null || echo "0")
    RAM_USED=$(free -m 2>/dev/null | awk '/Mem:/ {print $3}')
    RAM_TOTAL=$(free -m 2>/dev/null | awk '/Mem:/ {print $2}')
    
    printf "\033[1;36m"
    printf "  NODE: %-18s | UPTIME: %-6ss | RAM: %sMB / %sMB (100%% VOLATILE)\n" "$HOSTNAME_VAL" "$UPTIME_VAL" "$RAM_USED" "$RAM_TOTAL"
    printf "  HOST DISKS: \033[1;32m[WRITE-LOCKED]\033[1;36m | FORENSICS: \033[1;32m[AMNESIC ZERO-TRACE]\033[1;36m | ENGINE: \033[1;33mAAYU 1.5.0\033[0m\n"
    printf "\033[1;33m"
    echo "--------------------------------------------------------------------------------"
    echo "  [DEFENSE & TELEMETRY]                 [OFFENSE, RECON & FORENSICS]"
    printf "\033[0m"
    echo "  1) [HUD] flash-hud    Live Telemetry  4) [SCN] flash-scan   Fast Port Scanner"
    echo "  2) [SEC] flash-shield Stealth Armor   5) [SNF] flash-sniff  Traffic & Sockets"
    echo "  3) [MAC] flash-spoof  MAC/Host Cloak  6) [DNS] flash-dns    DNS Leak Auditor"
    echo "  D) [OFF] flash-kill   Hardware Disarm A) [ASM] flash-disasm Binary Inspector"
    echo "                                        B) [HEX] flash-hash   Crypto Hasher"
    printf "\033[1;33m"
    echo "--------------------------------------------------------------------------------"
    echo "  [DEVELOPMENT & RUNTIME]               [SYSTEM INTEGRITY & BENCHMARK]"
    printf "\033[0m"
    echo "  7) [AAY] aayu         Intent Engine   T) [TST] flash-test-all Verify Arsenal"
    echo "  8) [IDE] flash-code   Live In-RAM IDE M) [BEN] flash-benchmark 1000-Pt Score"
    echo "  9) [WEB] flash-web    Cyber Dashboard W) [WIP] flash-wipe   Emergency RAM Wipe"
    echo "  C) [BOX] flash-sandbox Private /proc  Q) [SHL] Root Shell   Direct Ash Console"
    printf "\033[1;33m"
    echo "================================================================================"
    printf "\033[1;32m  Hiraishin-Console> \033[0m"
    
    read -r CHOICE
    case "$CHOICE" in
        1)
            /bin/flash-hud
            ;;
        2)
            /bin/flash-shield
            ;;
        3)
            /bin/flash-spoof
            ;;
        4)
            printf "\033[1;36mTarget IP/Host [127.0.0.1]: \033[0m"
            read -r TGT
            if [ -z "$TGT" ]; then TGT="127.0.0.1"; fi
            /bin/flash-scan "$TGT" 1 1024
            ;;
        5)
            /bin/flash-sniff
            ;;
        6)
            printf "\033[1;36mDomain to audit [google.com]: \033[0m"
            read -r DOM
            if [ -z "$DOM" ]; then DOM="google.com"; fi
            /bin/flash-dns "$DOM"
            ;;
        7)
            /bin/aayu repl
            ;;
        8)
            /bin/flash-code
            ;;
        9)
            echo "[*] Launching In-Memory Web Server in background on port 8080..."
            /bin/flash-web 8080 &
            sleep 1
            echo "[+] Web Server is running on http://localhost:8080"
            ;;
        [aA])
            printf "\033[1;36mBinary path to inspect [/bin/busybox]: \033[0m"
            read -r BPATH
            if [ -z "$BPATH" ]; then BPATH="/bin/busybox"; fi
            /bin/flash-disasm "$BPATH"
            ;;
        [bB])
            printf "\033[1;36mTarget file or text string: \033[0m"
            read -r HVAL
            if [ -z "$HVAL" ]; then HVAL="yellow-flash-hiraishin"; fi
            /bin/flash-hash "$HVAL"
            ;;
        [cC])
            echo "[*] Spawning sandbox container subshell with private /proc..."
            /bin/flash-sandbox /bin/sh
            ;;
        [dD])
            printf "\033[1;31mDisarm target [cam / mic / all]: \033[0m"
            read -r KTGT
            if [ -z "$KTGT" ]; then KTGT="all"; fi
            /bin/flash-kill "$KTGT"
            ;;
        [tT])
            /bin/flash-test-all
            ;;
        [mM])
            /bin/flash-benchmark
            ;;
        [wW])
            printf "\033[1;31m[!] WARNING: This will immediately scrub volatile memory and power off! Confirm? [y/N]: \033[0m"
            read -r CONFIRM
            case "$CONFIRM" in
                [yY]|[yY][eE][sS])
                    /bin/flash-wipe
                    ;;
                *)
                    echo "[*] Wipe aborted."
                    ;;
            esac
            ;;
        [qQ]|exit)
            echo "[*] Exiting Hiraishin Matrix. Dropping to Root Terminal Shell..."
            echo "[*] (Type 'flash-menu' at any time to return to this menu)"
            break
            ;;
        *)
            echo "Invalid selection. Enter 1-9, A-D, T, M, W, or Q."
            ;;
    esac
    printf "\n\033[1;33m[Press ENTER to return to Hiraishin Matrix]\033[0m"
    read -r DUMMY
done
""").encode('utf-8'), 0o100755, 0, 0)'''

text = old_menu_pattern.sub(clean_menu, text)
with open(r'd:\yellow-flash\scripts\assemble_yellow_flash.py', 'w', encoding='utf-8') as f:
    f.write(text)

print("[+] Successfully updated flash-menu in assemble_yellow_flash.py")
