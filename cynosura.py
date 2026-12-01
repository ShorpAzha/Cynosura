# Make by ShorpAzha

# region Importations

from time import gmtime, strftime
import os

# region Constantes

SCORE_FILE = 'data-save/score.txt'

class CynoSys:
    """Systéme de sauvegarde"""
    def __init__(self):
        self.LOG = {
            0:'Action', 1:'Warning', 2:'Error',
            10:'Unknow',
            11:'get_data() info:', 12:'set_data() info:',
            100:'data-save/score.txt'
        }

    # region Fonctions get/set

    def get_data(self, filename:str):
        try:
            file=open(filename, 'r')
            content=file.read()
            file.close()
            self.log_debug_add(0, 11, content)
            return content
        except OSError as e:
            self.log_debug_add(2, 11, f'Cannot open {filename}, OSerror: {e}')
            print(f'Cannot open {filename}, see debug.txt for more info')

    def set_data(self, filename:str, string:str):
        try:
            file=open(filename, 'a')
            file.write(str(string))
            file.close()
            self.log_debug_add(0, 12, string+' added to '+filename)
        except OSError as e:
            self.log_debug_add(2, 12, f'Cannot open {filename}, OSerror: {e}')
            print(f'Cannot open {filename}, see debug.txt for more info')

    # region Fonctions Log

    def log_debug_add(self, lg_type:int, lg_action:int, lg_data:str):
        file=open('debug.txt','a')
        now=strftime('%Y-%m-%d %H:%M:%S', gmtime())
        content=f'[{now}]-[{self.LOG[lg_type]}] {self.LOG[lg_action]} {str(lg_data)}\n'
        file.write(content)
        file.close()