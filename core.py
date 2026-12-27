import re
from pathlib import Path
ASSIGN=re.compile(r"^\s*(?:export\s+)?([A-Za-z_][A-Za-z0-9_]*)\s*=\s*(.*)$")
def read(path):
    if not path:raise ValueError("Choose an env file.")
    p=Path(path)
    if p.stat().st_size>2_000_000:raise ValueError("File limit: 2 MB.")
    with p.open(encoding="utf-8-sig",newline="") as f:return f.read()
def keys(text):
    result=[]
    for n,line in enumerate(text.splitlines(),1):
        if not line.strip() or line.lstrip().startswith("#"):continue
        m=ASSIGN.fullmatch(line)
        if not m:raise ValueError(f"Unsupported assignment on line {n} (content hidden).")
        name,value=m.groups()
        if value.startswith(("'",'"')):
            quote=value[0];escaped=False;end=None
            for i,c in enumerate(value[1:],1):
                if escaped:escaped=False;continue
                if quote=='"' and c=="\\":escaped=True;continue
                if c==quote:end=i;break
            if end is None or (value[end+1:].strip() and not value[end+1:].lstrip().startswith("#")):raise ValueError(f"Unsupported quoted value on line {n}.")
        elif value.endswith("\\"):
            raise ValueError(f"Unsupported continuation on line {n}.")
        if name in result:raise ValueError(f"Duplicate key on line {n}: {name}.")
        result.append(name)
    return result
def diff(template,current):
    a=keys(template);b=keys(current)
    return [k for k in a if k not in b],[k for k in b if k not in a]
def report(template,current):
    a,b=diff(read(template),read(current))
    return f"Missing: {len(a)}\n"+"\n".join(a)+f"\nExtra: {len(b)}\n"+"\n".join(b)
def create(template,current,output):
    if not output:raise ValueError("Choose a private NEW output file.")
    source=read(current);missing,_=diff(read(template),source)
    sep="\r\n" if "\r\n" in source else "\n"
    if missing:
        source+=("" if not source or source.endswith(("\r","\n")) else sep)+sep.join(k+"=" for k in missing)+sep
    # Exclusive creation; restrictive POSIX permissions. Windows inherits destination ACL.
    import os
    fd=os.open(output,os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600)
    with os.fdopen(fd,"w",encoding="utf-8",newline="") as f:f.write(source)
    return f"Created private config with {len(missing)} blank keys. Values not displayed."
