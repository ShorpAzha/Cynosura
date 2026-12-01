# Make by ShorpAzha

# region Importations

from time import gmtime, strftime
import os

# region Constantes

SCORE_FILE = 'data-save/score.csv'

LOG = {
    0:'Action', 1:'Warning', 2:'Error',
    10:'Unknow',
    11:'get_data() info:', 12:'set_data() info:'
}

# region csv converter

def csv_convert(list_data):
    content = []
    for i in range(len(list_data)):
        try:
            content.append(float(list_data[i]))
        except ValueError:
            content.append(list_data[i])
    return content

# region get/set/replace

def get_data(filename:str):
    try:
        file=open(filename, 'r')
        content=file.readlines()
        file.close()
        log_debug_add(0, 11, content)
        return content
    except OSError as e:
        log_debug_add(2, 11, f'Cannot open {filename}, OSerror: {e}')
        print(f'Cannot open {filename}, see debug.txt for more info')

def set_data(filename:str, string:str, mode:str):
    try:
        file=open(filename, mode)
        file.write(str(string))
        file.close()
        log_debug_add(0, 12, string+' added to '+filename)
    except OSError as e:
        log_debug_add(2, 12, f'Cannot open {filename}, OSerror: {e}')
        print(f'Cannot open {filename}, see debug.txt for more info')

def replace_data(filename:str, score:float, name:str):
    data = convert(filename)
    for i in range(len(data)):
        (d_name, d_score) = data[i]
        if d_name == name:
            data[i] = (d_name, score)
    set_data(filename, rv_convert(data), "w")

# region convertx2/find score

def convert(filename:str):
    return [tuple(csv_convert(ligne.strip().split(","))) for ligne in get_data(filename) if ligne.strip()]

def rv_convert(data:list):
    return '\n'.join(','.join(str(val) for val in ligne) for ligne in data)+'\n'


def find_score(filename:str, name:str):
    data = convert(filename)
    for i in range(len(data)):
        (d_name, d_score) = data[i]
        if d_name == name:
            return d_score
    return 0

# region Fonctions Log

def log_debug_add(lg_type:int, lg_action:int, lg_data:str):
    file=open('data-save/debug.txt','a')
    now=strftime('%Y-%m-%d %H:%M:%S', gmtime())
    content=f'[{now}]-[{LOG[lg_type]}] {LOG[lg_action]} {str(lg_data)}\n'
    file.write(content)
    file.close()

# region Class: Player

class player:
    """Sauvegarde pour 1 joueur"""
    def __init__(self, name:str):
        self.name = name
        self.score = find_score(SCORE_FILE ,name)
        self.allready_played = bool(self.score)
    
    def on_quit(self, score_final:float):
        self.score = self.score + score_final
        if self.allready_played:
            replace_data(SCORE_FILE, self.score, self.name)
        else:
            set_data(SCORE_FILE, self.name+','+str(self.score), "a")

# region Class: Game

class game:
    def __init__(self):
        self.players = []

    def add_player(self, name:str):
        self.players.append(player(name))

    def delete_player(self, name:str):
        for i in range(len(self.players)):
            if self.players[i].name == name:
                del self.players[i]

    def on_quit(self, datas:list):
        for i in range(len(datas)):
            (name, score) = datas[i]
            for j in range(len(self.players)):
                if name == self.players[j].name:
                    self.players[j].on_quit(score)