#!/usr/bin/env python3
import sys
import os
import signal as sig
import time
import psutil
import random

myname=sys.argv[1]
print("bonjour, je suis " + myname + ", mon pid=" + str(os.getpid()))
pid1=os.getpid()

# signaux utilisés
sPierre  = sig.SIGRTMIN+1
sFeuille = sig.SIGRTMIN+2
sCiseaux = sig.SIGRTMIN+3

s1=0

# scores
j1=0
j2=0
# gagnant
g=0

def signal_handler(s2, frame):
    print( "réception du signal ", str(s2) )
    if s1 == sPierre:
        if s2==sFeuille:
            g=2
            j2+=1
        if s2==sCiseaux:
            g=1
            j1+=1
    elif s1 == sFeuille:
        if s2==sCiseaux:
            g=2
            j2+=1
        elif s2==sPierre:
            g=1
            j1+=1
    elif s1 == sCiseaux:
        if s2==sPierre:
            g=2
            j2+=1
        elif s2==sFeuille:
            g=1
            j1+=1

    if s1==s2:
        print("égalité")
    elif g == 1:
        print("vous avez gagné")
    else:
        print("vous avez perdu")

# code pour récupérer les PID des process de nom "pfc.py"
pid2=0
nbj=0
while nbj<2:
    for proc in psutil.process_iter(["pid", "name", "cmdline"]):
        try:
            cmd = proc.info["cmdline"]
            if cmd and "pfc.py" in " ".join(cmd):
                nbj+=1
                print(" -joueur " + cmd[-1] + ", pid=" + str(proc.pid) )
                if cmd[-1] != myname:
                    pid2=proc.pid
                    print ("PID de l'autre=" + str(pid2) )
        except (psutil.NoSuchProcess, psutil.AccessDenied, psutil.ZombieProcess):
            pass
    time.sleep(1)
  
print ("on peut démarrer!" )

x=0
ancienne_valeur=0
while True:
    sec = int(time.time())
    if sec > ancienne_valeur:
        print("etape " + str(x) )
        x+=1
        ancienne_valeur = sec
        r = random.randint(0, 2)

        if r==0:
            print( "envoi de PIERRE")
            s1=sPierre
        elif r==1:
            print( "envoi de FEUILLE")
            s1=sFeuille
        else:
            print( "envoi de CISEAUX")
            s1=sCiseaux
      
        os.kill(pid2, s1)