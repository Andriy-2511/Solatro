from pathlib import Path
import os, json, re

##################

gameover = False
mano_extra_uso = False
round_attuale = 0
target = 0
punteggio = 0
punti_spendibili = 0
mani_giocate = []
scarti = 0
inventario = {
    "carta_extra" : {"ottenuto" : False , "costo" : 10 , "nome" : "carta extra"},
    "scarto_extra" : {"ottenuto" : False , "costo" : 20 , "nome" : "scarto extra"},
    "25_extra" : {"ottenuto" : False , "costo" : 50 , "nome" : "25 extra"},
    "mano_extra" : {"ottenuto" : False , "costo" : 75 , "nome" : "mano extra"},
    "doppi_punti" : {"ottenuto" : False , "costo" : 100 , "nome" : "doppi punti"},
    "scudo" : {"ottenuto" : False , "costo" : 125 , "nome" : "scudo"}
    }
lista_inventario = list(inventario.keys())
costi_inventario = [str(inventario[elm]["costo"]) for elm in inventario.keys()]
MANI_POKER = {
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
CONFERME = {"y","s","si","yes"}
cartella = Path("dati/salvataggi")
file_salvataggio_usato = ""

##################

def clear():
    os.system('cls' if os.name == 'nt' else 'clear')
    
def shop(punti):
    clear()
    print (f"\t\t\tshop\npuoi spendere {punti} punti\n")
    for i in range(0,len(lista_inventario) -1,2):
        print("+","-"*23,"+","-"*23,"+",sep="")
        
        col1 = f"{'[X]' if inventario[lista_inventario[i]]["ottenuto"] else inventario[lista_inventario[i]]["costo"]} : {inventario[lista_inventario[i]]["nome"]}"
        col2 = f"{'[X]' if inventario[lista_inventario[i+1]]["ottenuto"] else inventario[lista_inventario[i+1]]["costo"]} : {inventario[lista_inventario[i+1]]["nome"]}"

        print(f"| {col1:<21} | {col2:<21} |")
        
    print("+","-"*23,"+","-"*23,"+",sep="")
    print()

def info():
    print (f"il target da battere per il round {round_attuale} è: {target}\n\n","-"*20,sep="")
    
    i = 0
    print (f"\n{'mani valide:':<30} | shop:")
    for s in MANI_POKER:
        col_poker = f"{s} : {MANI_POKER[s]}"
    
        try:
            stato = "[X]" if inventario[lista_inventario[i]]["ottenuto"] else inventario[lista_inventario[i]]["costo"]
            col_inv = f"{stato} : {inventario[lista_inventario[i]]["nome"]}"
        
            print(f"{col_poker:<30} | {col_inv}")
            i += 1
        except IndexError:
            print(f"{col_poker:<30} |")

    print("\n","-"*20,sep="")

def mani_scarti_giocati ():
    print (f"\nle mani giocate sono:\t\tGli scarti che hai usato: {scarti}")
    if len(mani_giocate) == 0:
        print ("...\n...\n...")
    else:
        for i in range(len(mani_giocate)):
            print(mani_giocate[i][0]," x2" if mani_giocate[i][1] == True else ""," : ",MANI_POKER[mani_giocate[i][0]],sep="")
        if i < 2:
            for _ in range (i,2):
                print ("...")
    print("-"*10,f"\n{punteggio} / {target} punti") 

def crea_salvatggio():
    while True:
        nome = input("\nChe nome vuoi dare al salvataggio?\n").lower().strip()
        if nome == "":
            for i in range(11):
                if f"salvataggio_solatro_{i}.json" not in file_salvataggi:
                    nome_File = f"salvataggio_solatro_{i}.json"
                    break
            else:
                print ("troppo salvataggi al momento\ncarica un salvataggio incompleto o crea con un nome personalizato\n")
                continue
        elif re.fullmatch(r"[\w_ ]{1,25}",nome):
            nome = nome.replace(" ","_")
            nome_File = f"salvataggio_solatro_{nome}.json"
        else:
            print (f"\"{nome}\" è un nome non valido\n")
            continue
        
        if nome_File in file_salvataggi:
            ris = input(f"Esiste un altro salvataggio chimato \"{nome_File.replace("_"," ")}\"\nVuoi sovrascrivere? [y/n]\n\n").lower().strip()
        else:
            ris = input(f"Il salvataggio si chiamerà \"{nome_File.replace("_"," ")}\"\nVuoi salvarlo cosi? [y/n]\n\n").lower().strip()
        
        if ris in CONFERME:
            break
                
    salva_partita(nome_File)
    return nome_File      

def carica_partita(nome_File):
    with open (cartella / nome_File,"r",encoding="UTF-8") as  file:
        salvataggio = json.load(file)
        salvataggio_per_round = salvataggio["salvataggio_round"]
        salvataggio_per_inventario = salvataggio["salvataggio_inventario"]
        return salvataggio_per_round , salvataggio_per_inventario
   
def salva_partita(nome_File):
    with open (cartella / nome_File,"w",encoding="UTF-8") as  file:
        json.dump({"salvataggio_round" : round_attuale , "salvataggio_inventario" : inventario}, file , indent=4 , ensure_ascii=False)
        salva_punteggio_round(nome_File)
        
def salva_punteggio_round(nome_File):
        with open("dati/round_raggunti_salvataggi.json","r",encoding="utf-8") as file:
            partite_attive = json.load(file)
        
        partite_attive[nome_File] = round_attuale
        
        with open("dati/round_raggunti_salvataggi.json","w",encoding="utf-8") as file:
            json.dump(partite_attive , file , indent=4 , ensure_ascii=False)

def reset(nome_File):
    Path(cartella / nome_File).unlink()
    with open("dati/round_raggunti_salvataggi.json","r",encoding="utf-8") as file:
        partite_attive = json.load(file)
        
    partite_attive.pop(nome_File , None)
        
    with open("dati/round_raggunti_salvataggi.json","w",encoding="utf-8") as file:
        json.dump(partite_attive , file , indent=4 , ensure_ascii=False)

##################

cartella.mkdir(parents=True, exist_ok= True)
file_salvataggi = list(cartella.glob("*"))
file_salvataggi = [elm.name for elm in file_salvataggi]

if not Path("dati/round_raggunti_salvataggi.json").exists():
    Path("dati/round_raggunti_salvataggi.json").write_text('{}', encoding="utf-8")

##################

print (r"""
 ___   ___   _        _    _____  ___   ___  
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
    print ('"start"\t\t per iniziare una nuova partita\n"continua"\t per continuare da dove hai lasciato\n"tutorial"\t per vedere come inserire i comandi\n')
    ris = input('Che cosa vuoi fare? ').lower().strip()
    if ris == "start":
        file_salvataggio_usato = crea_salvatggio()
        clear()
        break
    elif ris == "continua":
        try:
            if len(file_salvataggi) == 0:
                raise FileNotFoundError
            else:
                print ("\nSalvataggi trovati:")
                with open("dati/round_raggunti_salvataggi.json","r",encoding="utf-8") as file:
                    punteggi_round = json.load(file)
                    file_salvataggi.sort()
                    for i in range(len(file_salvataggi)):
                        try:
                            print(i,")  round:",punteggi_round[file_salvataggi[i]]+1,"\t",file_salvataggi[i][:-5].replace("_"," "))
                        except Keyerror:
                            print(i,")  round: NaN\t",file_salvataggi[i][:-5].replace("_"," "))
                
                ris = int(input("\nQuale salvataggio vuoi caricare?\n[inserisci l'indice del file nel elenco]\n\n"))
                file_salvataggio_usato = file_salvataggi[ris]
                round_attuale , inventario = carica_partita(file_salvataggio_usato)
                clear()
                break
        except FileNotFoundError :
            print ("Nessun file di salvataggio trovato")
        except (IndexError , ValueError) :
            print ("input non valido")
    elif ris == "tutorial":
        try:
            with open(Path("dati") / "tutorial.txt",encoding="UTF-8") as f:
                print(f.read())
        except FileNotFoundError:
            print ("File non trovato\n")
    else:
        print(f"\"{ris}\" non è una azione possibile\n")

##################

while not gameover: 
    
    round_attuale += 1
    target = round_attuale * 25
    
    info()
    
    while len(mani_giocate) < 3 or mano_extra_uso:
        mani_scarti_giocati ()
        print()
        
        if inventario["carta_extra"]["ottenuto"]:
            ris = input(f"Vuoi usare la {inventario["carta_extra"]["nome"]} [y/n]: ").lower().strip()
            if ris in CONFERME:
                inventario["carta_extra"]["ottenuto"] = False
            
        while True:
            mano = input("Quale azione vuoi fare?: ").lower().strip()
            
            if mano.isdecimal():
                if int(mano) in MANI_POKER or int(mano) == 25:
                    if mano == "25" and inventario["25_extra"]["ottenuto"]:
                        punteggio += 25
                        inventario["25_extra"]["ottenuto"] = False
                        break
                    elif int(mano) in MANI_POKER:
                        mani_giocate.append([int(mano),False])
                        punteggio += int(mano)
                        mano_extra_uso = False
                        break
                else:
                    print (f"{mano} non è un valore valido per giocare una mano")
            
            elif mano == "scarto":
                if scarti <3:
                    scarti += 1
                    break
                elif scarti == 3 and inventario["scarto_extra"]["ottenuto"]:
                    scarti += 1
                    inventario["scarto_extra"]["ottenuto"] = False
                    break
                else:
                    print("scarti esauriti")
            
            elif mano == "2x":
                    if inventario["doppi_punti"]["ottenuto"]:
                        while True:
                            mano = input("quanti punti vuoi raddoppiare?: ").lower().strip()
                            if mano.isdecimal():
                                if int(mano) in MANI_POKER:
                                    mani_giocate.append([int(mano),True])
                                    punteggio += int(mano) * 2
                                    inventario["doppi_punti"]["ottenuto"] = False
                                    mano_extra_uso = False
                                    break
                                else:
                                    print (f"{mano} non è un valore valido per giocare una mano")
                        break
            
            elif mano == "info":
                clear()
                info()
                mani_scarti_giocati ()
                print("\n","-"*20,"\n",sep="")
               
            else:
                print (f'"{mano}" non è un comando valido\n') 
                    
        if len(mani_giocate) >= 3: 
            if inventario["mano_extra"]["ottenuto"]:
                while True:
                    ris = input("vuoi usare la mano extra? [y/n] : ").strip().lower()
                    if ris in CONFERME:
                        mano_extra_uso = True
                        inventario["mano_extra"]["ottenuto"] = False
                    break 
        
##################        
          
    if target - punteggio < 25 and target - punteggio > 0 and inventario["25_extra"]["ottenuto"]:
        punteggio += 25
        inventario["25_extra"]["ottenuto"] = False
        
    punti_spendibili = punteggio - target
                
    if punti_spendibili < 0:
        if inventario["scudo"]["ottenuto"]:
            inventario["scudo"]["ottenuto"] = False
            punti_spendibili = 0
        else:
            gameover = True
            break
            
    while True:
        shop(punti_spendibili)
        print("\"valore oggetto\"\t : per comprare l'oggetto\n\"info\"\t\t\t : per vedere le informazioni sull'ultimo round\n\"continua\"\t\t : per continuare con il prossimo round")
        comando = input("che comando esegui?: ").lower().strip()
        if comando == "continua":
            break
        elif comando in costi_inventario:
            if punti_spendibili >= int(comando) and inventario[lista_inventario[costi_inventario.index(comando)]]["ottenuto"] == False:
                punti_spendibili -= int(comando)
                inventario[lista_inventario[costi_inventario.index(comando)]]["ottenuto"] = True
        elif comando == "info":
            mani_scarti_giocati()
            input("\npremi \"enter\" per continuare")
    
    salva_partita(file_salvataggio_usato)           
    mani_giocate, punteggio , punti_spendibili , scarti = [] , 0 , 0 , 0
    clear()
    
##################

clear()
reset(file_salvataggio_usato)
print ("game over")
mani_scarti_giocati ()