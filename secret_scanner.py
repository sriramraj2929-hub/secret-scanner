import os, re, sys
PATTERNS = {
 "AWS Access Key": r"AKIA[0-9A-Z]{16}",
 "GitHub Token": r"gh[pousr]_[A-Za-z0-9_]{36,}",
 "Generic API Key": r"(?i)(api[_-]?key|secret|token)\s*[:=]\s*['\"][A-Za-z0-9_\-]{16,}['\"]",
 "Password": r"(?i)password\s*[:=]\s*['\"][^'\"]{4,}['\"]",
 "Private Key": r"-----BEGIN (RSA |EC |OPENSSH )?PRIVATE KEY-----",
 "JWT": r"eyJ[A-Za-z0-9_-]+\.[A-Za-z0-9_-]+\.[A-Za-z0-9_-]+",
}
def scan(path):
    findings=[]
    for root,_,files in os.walk(path):
        for f in files:
            fp=os.path.join(root,f)
            try: lines=open(fp,errors="ignore").readlines()
            except: continue
            for i,line in enumerate(lines,1):
                for name,pat in PATTERNS.items():
                    if re.search(pat,line):
                        findings.append((fp,i,name))
    return findings
if __name__=="__main__":
    target=sys.argv[1] if len(sys.argv)>1 else "."
    results=scan(target)
    if not results: print("No secrets found. Clean!")
    for fp,i,name in results: print(f"[FOUND] {name} -> {fp}:{i}")
    print(f"\nTotal findings: {len(results)}")
