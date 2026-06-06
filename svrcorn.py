#!/usr/bin/env python3
"""
TELEGRAM REPORT TOOL V16 – POWERFUL EDITION
@TEAMSVRCORN | PROGRAMMER: AMAN PY
"""

import os
import sys
import asyncio
import time
import random
import json
from datetime import datetime

# Auto install telethon
try:
    from telethon import TelegramClient, functions, types
    from telethon.errors import SessionPasswordNeededError, FloodWaitError
    from telethon.tl.functions.account import ReportPeerRequest
except ImportError:
    os.system(f"{sys.executable} -m pip install telethon -q")
    from telethon import TelegramClient, functions, types
    from telethon.errors import SessionPasswordNeededError, FloodWaitError
    from telethon.tl.functions.account import ReportPeerRequest

# ==================== API CREDENTIALS ====================
API_ID = 36665494
API_HASH = "3cf64ece3199489eb26236aa0e64d6ee"

# ==================== COLORS ====================
R = '\033[91m'
G = '\033[92m'
Y = '\033[93m'
B = '\033[94m'
M = '\033[95m'
C = '\033[96m'
W = '\033[97m'
END = '\033[0m'

def p(text, color='w'):
    colors = {'r':R, 'g':G, 'y':Y, 'b':B, 'm':M, 'c':C, 'w':W}
    print(f"{colors.get(color, W)}{text}{END}")

def clear():
    os.system('clear' if os.name != 'nt' else 'cls')

def box(title, lines, col='c'):
    p("┌" + "─" * 50 + "┐", col)
    p(f"│ {title:<48} │", col)
    p("├" + "─" * 50 + "┤", col)
    for l in lines:
        p(f"│ {l[:48]:<48} │", col)
    p("└" + "─" * 50 + "┘", col)

def header():
    clear()
    p("═" * 52, 'r')
    p("   TELEGRAM REPORT TOOL V16 – POWERFUL", 'r')
    p("   @TEAMSVRCORN | AMAN PY", 'c')
    p("═" * 52, 'r')
    print()

# ==================== 15+ REPORT REASONS WITH TIME ====================
REASONS = {
    "1": {"name": "CHILD ABUSE", "reason": types.InputReportReasonChildAbuse(), "time": "24-48 HOURS"},
    "2": {"name": "PEDOPHILIA", "reason": types.InputReportReasonChildAbuse(), "time": "24-48 HOURS"},
    "3": {"name": "TERRORISM", "reason": types.InputReportReasonViolence(), "time": "24-48 HOURS"},
    "4": {"name": "SCAM/FRAUD", "reason": types.InputReportReasonOther(), "time": "2-5 DAYS"},
    "5": {"name": "CRYPTO SCAM", "reason": types.InputReportReasonOther(), "time": "2-5 DAYS"},
    "6": {"name": "UPI FRAUD", "reason": types.InputReportReasonOther(), "time": "2-5 DAYS"},
    "7": {"name": "FAKE ACCOUNT", "reason": types.InputReportReasonFake(), "time": "5-10 DAYS"},
    "8": {"name": "HARASSMENT", "reason": types.InputReportReasonViolence(), "time": "2-5 DAYS"},
    "9": {"name": "HATE SPEECH", "reason": types.InputReportReasonViolence(), "time": "2-5 DAYS"},
    "10": {"name": "VIOLENCE", "reason": types.InputReportReasonViolence(), "time": "2-5 DAYS"},
    "11": {"name": "DOXXING", "reason": types.InputReportReasonPersonalDetails(), "time": "2-5 DAYS"},
    "12": {"name": "DRUGS", "reason": types.InputReportReasonIllegalDrugs(), "time": "2-5 DAYS"},
    "13": {"name": "WEAPONS", "reason": types.InputReportReasonIllegalDrugs(), "time": "2-5 DAYS"},
    "14": {"name": "SPAM", "reason": types.InputReportReasonSpam(), "time": "24-72 HOURS"},
    "15": {"name": "PORNOGRAPHY", "reason": types.InputReportReasonPornography(), "time": "2-5 DAYS"},
    "16": {"name": "IP GRABBER", "reason": types.InputReportReasonOther(), "time": "2-5 DAYS"},
    "17": {"name": "ROMANCE SCAM", "reason": types.InputReportReasonOther(), "time": "2-5 DAYS"}
}

TARGETS = {"1": "USER", "2": "CHANNEL", "3": "GROUP", "4": "BOT"}

# ==================== AUTO LONG PROMPT GENERATOR ====================
def generate_prompt(target_name, target_user, target_id, target_type, reason_name, evidence, notes):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S UTC")
    prompt = f"""
╔══════════════════════════════════════════════════════════════════╗
║                    OFFICIAL TELEGRAM REPORT                      ║
╚══════════════════════════════════════════════════════════════════╝

📌 TARGET INFORMATION
   • Type     : {target_type}
   • Name     : {target_name}
   • Username : @{target_user}
   • ID       : {target_id}

🔞 VIOLATION CATEGORY: {reason_name}

📋 DETAILED DESCRIPTION
The above-mentioned account has been observed violating Telegram's Terms of Service
through {reason_name.lower()} activities. This account has been reported by multiple
users for the same violation pattern.

• The account engages in {reason_name.lower()} that clearly violates Telegram policies
• Multiple victims have reported similar experiences with this account
• The account continues its activities despite previous warnings

📎 EVIDENCE / SCREENSHOTS
{evidence if evidence else "Screenshots and chat logs are available upon request."}

📝 ADDITIONAL NOTES
{notes if notes else "This account requires immediate investigation."}

📅 REPORT DATE: {timestamp}

🏆 REPORTED BY
   • Tool: TELEGRAM REPORT TOOL V16
   • Programmer: AMAN PY | Channel: @TEAMSVRCORN

⚠️ This report is submitted in good faith. Please investigate and take appropriate action.
"""
    return prompt

# ==================== ACCOUNT CLASS ====================
class Account:
    def __init__(self, phone):
        self.phone = phone
        self.session = f"sessions/{phone.replace('+', '')}"

def load_accounts():
    if os.path.exists("accounts.json"):
        with open("accounts.json", 'r') as f:
            return [Account(p) for p in json.load(f)]
    return []

def save_accounts(accs):
    with open("accounts.json", 'w') as f:
        json.dump([a.phone for a in accs], f, indent=2)

# ==================== LOGIN ====================
async def login(acc):
    os.makedirs("sessions", exist_ok=True)
    client = TelegramClient(acc.session, API_ID, API_HASH)
    await client.connect()
    if not await client.is_user_authorized():
        p(f"   🔐 Logging {acc.phone}...", 'y')
        await client.send_code_request(acc.phone)
        code = input("   OTP: ").strip()
        try:
            await client.sign_in(acc.phone, code)
        except SessionPasswordNeededError:
            pwd = input("   2FA: ").strip()
            await client.sign_in(password=pwd)
        p(f"   ✅ {acc.phone} authorized", 'g')
    else:
        p(f"   ✅ {acc.phone} ready", 'g')
    return client

# ==================== RESOLVE TARGET ====================
async def resolve(client, inp):
    inp = inp.strip().lstrip('@')
    if inp.isdigit():
        try:
            return await client.get_entity(int(inp))
        except:
            pass
    try:
        return await client.get_entity(inp)
    except:
        pass
    return None

# ==================== SEND REPORT ====================
async def send_report(client, entity, reason_obj, msg):
    try:
        if isinstance(reason_obj, types.InputReportReasonOther) and msg:
            await client(ReportPeerRequest(peer=entity, reason=reason_obj, message=msg))
        else:
            await client(ReportPeerRequest(peer=entity, reason=reason_obj))
        return True
    except FloodWaitError as e:
        p(f"   ⚠️ Wait {e.seconds}s", 'y')
        await asyncio.sleep(e.seconds)
        return True
    except Exception as e:
        p(f"   ❌ Error: {e}", 'r')
        return False

async def report_from_acc(acc, entity, reason_obj, cnt, msg):
    client = await login(acc)
    if not client:
        return 0
    success = 0
    for i in range(cnt):
        p(f"      [{i+1}/{cnt}] Sending...", 'c')
        if await send_report(client, entity, reason_obj, msg):
            success += 1
            p(f"      ✅ Sent", 'g')
        else:
            p(f"      ❌ Failed", 'r')
        if i < cnt - 1:
            await asyncio.sleep(random.uniform(2, 4))
    await client.disconnect()
    return success

# ==================== MAIN ====================
async def main():
    header()
    
    # Load accounts
    accs = load_accounts()
    p(f"\n📋 Accounts: {len(accs)}", 'c')
    
    if input("\n   Add accounts? (y/n): ").lower() == 'y':
        while True:
            ph = input("   Phone (+code): ").strip()
            if ph and not any(a.phone == ph for a in accs):
                accs.append(Account(ph))
                p(f"   ✅ Added {ph}", 'g')
            else:
                p("   ❌ Invalid", 'r')
            if input("   Add another? (y/n): ").lower() != 'y':
                break
        save_accounts(accs)
    
    if not accs:
        p("   ❌ No accounts!", 'r')
        return
    
    # Target type
    print()
    for k, v in TARGETS.items():
        p(f"   [{k}] {v}", 'c')
    tt = input("\n   Target type (1-4): ").strip()
    while tt not in TARGETS:
        p("   Invalid", 'r')
        tt = input("   Target type (1-4): ").strip()
    ttype = TARGETS[tt]
    
    # Target input
    target = input(f"\n   {ttype} username/ID: ").strip()
    if not target:
        p("   ❌ Required", 'r')
        return
    
    # Resolve target
    temp = await login(accs[0])
    ent = await resolve(temp, target)
    await temp.disconnect()
    
    if not ent:
        p("   ❌ Target not found", 'r')
        return
    
    tname = getattr(ent, 'title', getattr(ent, 'first_name', getattr(ent, 'username', target)))
    tuname = getattr(ent, 'username', target) if hasattr(ent, 'username') else target
    tid = getattr(ent, 'id', '?')
    p(f"   ✅ Target: {tname} (ID: {tid})", 'g')
    
    # Show reasons
    print()
    items = list(REASONS.items())
    for i in range(0, len(items), 3):
        line = ""
        for j in range(3):
            if i + j < len(items):
                k, v = items[i + j]
                line += f" [{k:2}] {v['name'][:14]:<14} {v['time']:<10}"
        p(line, 'w')
    
    rc = input("\n   Reason (1-17): ").strip()
    while rc not in REASONS:
        p("   Invalid", 'r')
        rc = input("   Reason (1-17): ").strip()
    reason = REASONS[rc]
    p(f"   ✓ {reason['name']} → {reason['time']}", 'g')
    
    # Evidence and notes
    ev = input("\n   📎 Evidence URL: ").strip()
    notes = input("   📝 Additional notes: ").strip()
    
    # Generate long prompt
    prompt = generate_prompt(tname, tuname, tid, ttype, reason['name'], ev, notes)
    
    # Preview
    print()
    box("REPORT PREVIEW", prompt.split('\n')[:12], 'c')
    
    # Reports per account
    cnt = input("\n   🔁 Reports per account (1-20, default 3): ").strip()
    cnt = int(cnt) if cnt.isdigit() else 3
    cnt = max(1, min(cnt, 20))
    
    # Use all accounts
    use_all = input(f"\n   📱 Use all {len(accs)} accounts? (y/n, default y): ").lower() != 'n'
    use_accs = accs if use_all else []
    if not use_all:
        print("   Select accounts (comma):")
        for i, a in enumerate(accs, 1):
            print(f"      {i}. {a.phone}")
        sel = input("   Numbers: ").strip()
        for s in sel.split(','):
            try:
                i = int(s.strip()) - 1
                if 0 <= i < len(accs):
                    use_accs.append(accs[i])
            except:
                pass
        if not use_accs:
            use_accs = accs
    
    total = len(use_accs) * cnt
    
    # Confirmation
    print()
    box("CONFIRMATION", [
        f"Target: {tname}",
        f"Reason: {reason['name']}",
        f"Reports: {cnt} x {len(use_accs)} = {total}",
        f"Action: {reason['time']}"
    ], 'g')
    
    confirm = input("\n🚀 Send REAL reports? (yes to confirm): ").lower()
    if confirm != 'yes':
        p("   Cancelled.", 'r')
        return
    
    # Send reports
    p("\n┌──────────────────────────────────────────────────┐", 'g')
    p("│                 SENDING REPORTS                   │', 'g')
    p("└──────────────────────────────────────────────────┘", 'g')
    
    total_ok = 0
    for idx, acc in enumerate(use_accs, 1):
        p(f"\n📱 [{idx}/{len(use_accs)}] {acc.phone}", 'b')
        ok = await report_from_acc(acc, ent, reason['reason'], cnt, prompt)
        total_ok += ok
        if idx < len(use_accs):
            await asyncio.sleep(random.uniform(3, 6))
    
    # Final
    print("\n" + "═" * 52)
    p("                 FINAL REPORT", 'g')
    print("═" * 52)
    p(f"   ✅ Successful: {total_ok}/{total}", 'g')
    p(f"   🎯 Target: {tname}", 'w')
    
    # Log
    log = {"time": str(datetime.now()), "target": tname, "reason": reason['name'], "sent": total_ok}
    try:
        with open("log.json", 'r') as f:
            logs = json.load(f)
    except:
        logs = []
    logs.append(log)
    with open("log.json", 'w') as f:
        json.dump(logs, f, indent=2)
    
    p("\n🏆 @TEAMSVRCORN | PROGRAMMER: AMAN PY", 'm')
    p("✅ Done.\n", 'g')

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        p("\n[✗] Stopped.", 'r')
    except Exception as e:
        p(f"\n[✗] Error: {e}", 'r')
