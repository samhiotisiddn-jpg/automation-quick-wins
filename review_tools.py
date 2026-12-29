#!/usr/bin/env python3
"""Offline review tools. No network, restart, payment, messaging or customer writes."""
import argparse
import collections
import email
import email.policy
import json
import math
import re
import sys
from pathlib import Path

MAX_EMAIL = 1_000_000
MAX_JSON = 8_000_000
OPT_OUT = re.compile(r"\b(unsubscribe|remove me|stop emailing|stop contacting|opt out)\b", re.I)
DECLINE = re.compile(r"\b(not interested|no thanks|not now|do not want)\b", re.I)
ENQUIRY = re.compile(r"\b(interest(?:ed)?|pricing|price|quote|proposal|book|availability|more info(?:rmation)?|tell me more|call me|keen|yes please)\b", re.I)
QUOTED = re.compile(r"^\s*(?:>|on .+wrote:\s*$|[- ]*original message[- ]*)", re.I)

def classify_email(raw):
    """Classify only plain-text reply body, never identity, headers or attachments."""
    if not isinstance(raw, bytes) or len(raw) > MAX_EMAIL: return "review"
    try:
        msg = email.message_from_bytes(raw, policy=email.policy.default)
        part = msg.get_body(preferencelist=("plain",))
        if not part or part.get_content_disposition() == "attachment": return "review"
        body = part.get_content()
        if not isinstance(body,str): return "review"
    except (ValueError, TypeError, UnicodeError, LookupError, AttributeError):
        return "review"
    lines=[]
    for line in body.splitlines():
        if QUOTED.match(line) or line.strip()=="--": break
        lines.append(line)
    text="\n".join(lines)
    if OPT_OUT.search(text): return "opt_out"
    if DECLINE.search(text): return "declined"
    if ENQUIRY.search(text) or "?" in text: return "enquiry"
    return "review"

def assess_checkout(s, link, price, amount, currency):
    """Only classify a candidate. Direct payment/charge/refund/dispute reconciliation is separate."""
    if not isinstance(s,dict): return "hold"
    if s.get("payment_link")!=link or s.get("status")!="complete" or s.get("payment_status")!="paid":return "hold"
    if s.get("currency")!=currency or type(s.get("amount_total")) is not int or s["amount_total"]!=amount:return "hold"
    items=s.get("line_items")
    if isinstance(items,dict):
        if items.get("has_more") is not False:return "hold"
        items=items.get("data")
    if not isinstance(items,list) or len(items)!=1 or not isinstance(items[0],dict):return "hold"
    item=items[0]; p=item.get("price"); p=p.get("id") if isinstance(p,dict) else p
    if p!=price or type(item.get("quantity")) is not int or item["quantity"]!=1:return "hold"
    return "paid_candidate"

def checkout_summary(sessions, link, price, amount, currency):
    out={"paid_candidate":0,"hold":0,"conflict":0,"invalid":0}
    unique={}
    conflicts=set()
    for s in sessions:
        if not isinstance(s,dict) or not isinstance(s.get("id"),str) or not s["id"].strip():
            out["invalid"]+=1;continue
        ident=s["id"]
        # Compare only payment-relevant fields; personal fields are not read or printed.
        sig=json.dumps({k:s.get(k) for k in ("payment_link","status","payment_status","currency","amount_total","line_items")},sort_keys=True)
        state=assess_checkout(s,link,price,amount,currency)
        if ident in unique and unique[ident][0]!=sig:conflicts.add(ident)
        else:unique[ident]=(sig,state)
    for ident,(_,state) in unique.items():out["conflict" if ident in conflicts else state]+=1
    return out

def sessions_from_export(obj):
    if not isinstance(obj,dict) or obj.get("has_more") is not False or not isinstance(obj.get("data"),list):
        raise ValueError("Complete normalized export required (data list and has_more=false)")
    return obj["data"]

def pm2_summary(records):
    if not isinstance(records,list):raise ValueError("Expected PM2 array")
    out={"online":0,"needs_review":0,"unknown":0}
    for record in records:
        info=record.get("pm2_env") if isinstance(record,dict) else None
        status=info.get("status") if isinstance(info,dict) else None
        out["online" if status=="online" else "needs_review" if isinstance(status,str) and status else "unknown"]+=1
    return out

def capacity_value(volume,before,after,hourly,monthly):
    vals=(volume,before,after,hourly,monthly)
    if any(type(x) not in (int,float) or not math.isfinite(x) or x<0 for x in vals):
        raise ValueError("Inputs must be finite nonnegative numbers")
    hours=volume*(before-after)/60
    return {"hours_saved":hours,"capacity_value":hours*hourly,"net_monthly":hours*hourly-monthly}

def read_limited(path,limit):
    with Path(path).open("rb") as f:
        raw=f.read(limit+1)
    if len(raw)>limit:raise ValueError("Input exceeds size limit")
    return raw

def main(argv=None):
    parser=argparse.ArgumentParser(description=__doc__)
    sub=parser.add_subparsers(dest="command",required=True)
    p=sub.add_parser("email",help="review exported .eml files locally; aggregate categories only")
    p.add_argument("files",nargs="+",type=Path)
    p=sub.add_parser("checkout",help="review complete normalized checkout export; candidates only")
    p.add_argument("file",type=Path)
    p.add_argument("--link",required=True)
    p.add_argument("--price",required=True)
    p.add_argument("--amount",required=True,type=int,help="integer minor currency units")
    p.add_argument("--currency",default="aud")
    p=sub.add_parser("pm2",help="review a locally exported PM2 JSON process list")
    p.add_argument("file",type=Path)
    p=sub.add_parser("roi",help="hypothetical capacity calculation, not guaranteed savings")
    for name in ("volume","before","after","hourly","monthly"):p.add_argument(name,type=float)
    args=parser.parse_args(argv)
    try:
        if args.command=="email":
            counts=collections.Counter()
            for path in args.files:
                try:counts[classify_email(read_limited(path,MAX_EMAIL))]+=1
                except (OSError,ValueError):counts["review"]+=1
            result=dict(counts)
        elif args.command=="checkout":
            if args.amount<=0 or not re.fullmatch(r"[a-z]{3}",args.currency):raise ValueError("Invalid amount/currency")
            data=json.loads(read_limited(args.file,MAX_JSON))
            result=checkout_summary(sessions_from_export(data),args.link,args.price,args.amount,args.currency)
        elif args.command=="pm2":result=pm2_summary(json.loads(read_limited(args.file,MAX_JSON)))
        else:result=capacity_value(args.volume,args.before,args.after,args.hourly,args.monthly)
        print(json.dumps(result,sort_keys=True,allow_nan=False));return 0
    except (OSError, ValueError, TypeError, OverflowError):
        # Do not echo paths, credentials, provider error bodies or malformed payloads.
        print("Review failed: input unavailable, incomplete or invalid.",file=sys.stderr);return 2

if __name__=="__main__":sys.exit(main())
