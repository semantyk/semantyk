# Registra cada apertura de archivo en /home/user/.e1k y en el respaldo /mnt/project-files/mgt/.claves (inotify), para auditar accesos a claves.
import ctypes, os, struct, time, sys
libc=ctypes.CDLL("libc.so.6", use_errno=True)
IN_OPEN=0x20; IN_CREATE=0x100; IN_ACCESS=0x1
fd=libc.inotify_init()
root="/home/user/.e1k"; wd={}
def add(p):
    w=libc.inotify_add_watch(fd, p.encode(), IN_OPEN|IN_CREATE)
    if w>=0: wd[w]=p
for r in (root,"/mnt/project-files/mgt/.claves"):
  for dp,dn,fn in os.walk(r):
    if "__pycache__" in dp: continue
    add(dp)
log=open(root+"/acceso.log","a",buffering=1)
while True:
    buf=os.read(fd,65536); i=0
    while i<len(buf):
        w,mask,cookie,ln=struct.unpack_from("iIII",buf,i); name=buf[i+16:i+16+ln].rstrip(b"\0").decode(); i+=16+ln
        p=os.path.join(wd.get(w,"?"),name)
        if mask & IN_CREATE and os.path.isdir(p): add(p)
        if p.endswith(".pyc") or "acceso.log" in p: continue
        log.write(f"{time.time():.3f}\t{mask:#x}\t{p}\n")
