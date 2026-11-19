from time import sleep
import os, json 

##################

gameover = False
mano_extra_uso = False
round_attuale = 0
target = 0
punteggio = 0
punti_spendibili = 0
mani_giocate = []
scarti = 0
inventario = [
    {"ottenuto" : False , "costo" : 10 , "nome" : "carta extra"},
    {"ottenuto" : False , "costo" : 20 , "nome" : "scarto extra"},
    {"ottenuto" : False , "costo" : 50 , "nome" : "25 extra"},
    {"ottenuto" : False , "costo" : 75 , "nome" : "mano extra"},
    {"ottenuto" : False , "costo" : 100 , "nome" : "doppi punti"},
    {"ottenuto" : False , "costo" : 125 , "nome" : "scudo"}
    ]
mani_poker = {
    5 : "carta alta",
    10 : "coppia",
    20 : "doppia coppia",
    30 : "tris",
    40 : "scala",
    50 : "colore",
    60 : "full",
    100 : "poker",
    125 : "scala reale",
    150 : "scala reale massima"
    }

##################

def clear():
    os.system('cls' if os.name == 'nt' else 'clear')
    
def shop(punt):
    clear()
    print (f"\t\t\tshop\npuoi spendere {punt} punti\n")
    for i in range (0,5,2):
        print("+","-"*23,"+","-"*23,"+",sep="")
        
        col1 = f"{'[X]' if inventario[i]["ottenuto"] else inventario[i]["costo"]} : {inventario[i]["nome"]}"
        col2 = f"{'[X]' if inventario[i+1]["ottenuto"] else inventario[i+1]["costo"]} : {inventario[i+1]["nome"]}"

        print(f"| {col1:<21} | {col2:<21} |")

        
    print("+","-"*23,"+","-"*23,"+",sep="")
    print()

def carica_partita():
    with open ("salvataggio_solatro.json","r",encoding="UTF-8") as  file:
        salvataggio = json.load(file)
        salvataggio_per_round = salvataggio["salvataggio_round"]
        salvataggio_per_inventario = salvataggio["salvataggio_inventario"]
        return salvataggio_per_round , salvataggio_per_inventario
   
def salva_partita():
    with open ("salvataggio_solatro.json","w",encoding="UTF-8") as  file:
        json.dump({"salvataggio_round" : round_attuale , "salvataggio_inventario" : inventario}, file , indent=4 , ensure_ascii=False)
        
def reset():
    inventario_per_reset = [
    {"ottenuto" : False , "costo" : 10 , "nome" : "carta extra"},
    {"ottenuto" : False , "costo" : 20 , "nome" : "scarto extra"},
    {"ottenuto" : False , "costo" : 50 , "nome" : "25 extra"},
    {"ottenuto" : False , "costo" : 75 , "nome" : "mano extra"},
    {"ottenuto" : False , "costo" : 100 , "nome" : "doppi punti"},
    {"ottenuto" : False , "costo" : 125 , "nome" : "scudo"}
    ]
    round_per_reset = 0
    with open ("salvataggio_solatro.json","w",encoding="UTF-8") as  file:
        json.dump({"salvataggio_round" : round_per_reset , "salvataggio_inventario" : inventario_per_reset}, file , indent=4 , ensure_ascii=False)

##################

print (r""" ___   ___   _        _    _____  ___    ___  
/ __| / _ \ | |      /_\  |_   _|| _ \ / _ \ 
\__ \| (_) || |__   / _ \   | |  |   /| (_) |
|___/ \___/ |____| /_/ \_\  |_|  |_|_\ \___/ 

          .-----.  .-----.  .-----.
          |A    |  |J    |  |K    |
          |  ^  |  | :-) |  | <3  |
          |    A|  |    J|  |    K|
          '-----'  '-----'  '-----'
          """)
while True:
    ris = input('"start" per iniziare o "continua" per riprendere la partita: \n')
    if ris == "start":
        clear()
        break
    elif ris == "continua":
        try: 
            round_attuale , inventario = carica_partita()
            clear()
            break
        except:
            print ("file non esistente")

##################

while not gameover: 

    salva_partita()
    
    round_attuale += 1
    target = round_attuale * 25
    
    print (f"il target da battere per il round {round_attuale} è: {target}\n\n","-"*20,sep="")
    
    i = 0
    print (f"\n{'mani valide:':<30} | shop:")
    for s in mani_poker:
        col_poker = f"{s} : {mani_poker[s]}"
    
        try:
            stato = "[X]" if inventario[i]["ottenuto"] else inventario[i]["costo"]
            col_inv = f"{stato} : {inventario[i]["nome"]}"
        
            print(f"{col_poker:<30} | {col_inv}")
            i += 1
        except IndexError:
            print(f"{col_poker:<30} |")

    print("\n","-"*20,sep="")
    
    if inventario[0]["ottenuto"] == True:
        ris = input(f"Vuoi usare la {inventario[0]["nome"]} [y/n]: ").lower().strip()
        if ris == "y":
            inventario[0]["ottenuto"] = False
    
    while len(mani_giocate) < 3 or mano_extra_uso:
        mano_extra_uso = False
        print (f"\nle mani giocate sono:\t\tGli scarti che hai usato: {scarti}")
        if len(mani_giocate) == 0:
            print ("...\n...\n...")
        else:
            for i in range(len(mani_giocate)):
                print(mani_giocate[i][0]," x2" if mani_giocate[i][1] == True else ""," : ",mani_poker[mani_giocate[i][0]],sep="")
            if i < 2:
                for _ in range (i,2):
                    print ("...")
        print()
            
        while True:
            mano = input("quanti punti hai fatto: ").lower().strip()
            
            if mano in ["5","10","20","25","30","40","50","60","100","125","150"]:
                if mano == "25" and inventario[2]["ottenuto"]:
                    punteggio += 25
                    inventario[2]["ottenuto"] = False
                    break
                elif mano in ["5","10","20","30","40","50","60","100","125","150"]:
                    mani_giocate.append([int(mano),False])
                    punteggio += int(mano)
                    break
            
            elif mano == "scarto":
                if scarti <3:
                    scarti += 1
                    break
                elif scarti == 3 and inventario[1]["ottenuto"]:
                    scarti += 1
                    inventario[1]["ottenuto"] = False
                    break
            
            elif mano == "2x" and inventario[4]["ottenuto"]:
                    while True:
                        mano = input("quanti punti vuoi raddoppiare?: ").lower().strip()
                        if mano in ["5","10","20","30","40","50","60","100","125","150"]:
                            mani_giocate.append([int(mano),True])
                            punteggio += int(mano) * 2
                            inventario[4]["ottenuto"] = False
                            break
                    break
            
            elif mano == "info":
                print ("\n","-"*20,"\npippo\n","-"*20,"\n",sep="")
                    
        if punteggio < target:
            print ("mancano",target - punteggio,"punti")
        else:
            print ("sei",punteggio - target,"punti sopra")
            
        if len(mani_giocate) >= 3:
                
            if inventario[3]["ottenuto"]:
                while True:
                    ris = input("vuoi usare la mano extra? [y/n] : ").strip().lower()
                    
                    if ris == "y":
                        mano_extra_uso = True
                        inventario[3]["ottenuto"] = False
                        break
                    elif ris == "n":
                        break
        
##################        
        
    punti_spendibili = punteggio - target
            
    if punti_spendibili < 0:
        if inventario[5]["ottenuto"]:
            inventario[5]["ottenuto"] = False
            punti_spendibili = 0
        else:
            gameover = True
            break
            
    while True:
        shop(punti_spendibili)
        sleep(0.1)
        comando = input("continue: ").lower().strip()
        if comando == "continue":
            break
        elif comando in ["10","20","50","75","100","125"]:
            if punti_spendibili >= int(comando) and inventario[["10","20","50","75","100","125"].index(comando)]["ottenuto"] == False:
                punti_spendibili -= int(comando)
                inventario[["10","20","50","75","100","125"].index(comando)]["ottenuto"] = True
                    
    mani_giocate, punteggio , punti_spendibili , scarti = [] , 0 , 0 , 0
    clear()
    
##################

clear()
reset()
print ("game over")