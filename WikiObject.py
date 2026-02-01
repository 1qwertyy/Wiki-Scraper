<<<<<<< Updated upstream
from bs4 import BeautifulSoup
import requests
=======
>>>>>>> Stashed changes
import pandas as pd
import json
import wordfreq as fr
from io import StringIO
from functions import *
<<<<<<< Updated upstream
=======
import matplotlib.pyplot as plt
import numpy as np
import os
>>>>>>> Stashed changes

class WikiObject:

    def __init__(self, Fraza: str = '', Wiki = None, URL: str = WIKI, 
                 USE_LOCAL_FILE: bool = False):
        
        
        self.Wiki, self.URL, self.Fraza = set_info(URL = URL, 
                                                           USE_LOCAL_FILE = USE_LOCAL_FILE)

<<<<<<< Updated upstream
    #pomocnicza funckja
    def set_by_fraza(self, Fraza):
        Fraza = Fraza.replace(' ',"_")
        self.Wiki, self.URL, self.Fraza = set_info(Fraza, URL = self.URL)

    def summary(self, Fraza: str):
        self.set_by_fraza(Fraza)
        print(self.Wiki.find('p').text)

    def table(self, Fraza: str = '', n: int = 1, FIRST_ROW_IS_HEADER: bool = False): #brzydkie tabele
=======
    def set_by_fraza(self, Fraza = ''):
        if Fraza == '':
            return self.Wiki, self.Fraza, self.URL
        Fraza = Fraza.replace(' ',"_")
        self.Wiki, self.URL, self.Fraza = set_info(Fraza, URL = self.URL)


    def summary(self, Fraza: str = ''):
        if Fraza != '':
            self.set_by_fraza(Fraza)
        print(self.Wiki.find('p').text)

    def table(self, Fraza: str = '', n: int = 1, FIRST_ROW_IS_HEADER: bool = False):
>>>>>>> Stashed changes
        if Fraza != '':
            self.set_by_fraza(Fraza)
        table_text = self.Wiki.find_all('table')[n - 1]
        pd.read_html(StringIO(str(table_text)))[0].to_csv(self.Fraza+ '.csv', header=FIRST_ROW_IS_HEADER)

    def count_words(self, Fraza: str = '', URL: str =''):
        if Fraza != '':
            self.set_by_fraza(Fraza)
        counting(URL = self.URL)


<<<<<<< Updated upstream
    def analyze_relative_word_frequency(self, n: int, mode: str, chart: bool = False):
        
        with open(self.fraza + '.json', 'r') as file:
=======
    def analyze_relative_word_frequency(self, n: int = 10, mode: str = 'language', chart: str = ''):
        
        if mode not in ['language', 'article']:
            raise Exception('Niepoprawny argument "mode"')

        with open('word-counts.json', 'r') as file:
>>>>>>> Stashed changes
            words = json.load(file)
        
        a = 0
        for i in words:
            a = words[i] if words[i] > a else a
        for i in words:
            words[i] = words[i]/a

<<<<<<< Updated upstream
        tabela = pd.DataFrame(words, index = ['frq wiki'])
           
        tabela.loc['frq eng'] = [fr.word_frequency(col, 'en')/fr.word_frequency('the', 'en') 
                                 for col in iter(tabela.loc['frq wiki'])]
        
        #posortowac
        #zrobic czarta
=======
        tabela = pd.DataFrame(words, index = ['wiki'])
           
        tabela.loc['language'] = [fr.word_frequency(col, 'en')/fr.word_frequency('the', 'en') 
                                for col in iter(tabela)]
        tabela = tabela.loc[:, tabela.loc[mode].sort_values(ascending=False).index]
        tabela = tabela.iloc[:,0:n]
        tabela = tabela.T
        tabela.index.name = 'words'
        
        tabela.to_csv('tabela.csv')
        
        
        if chart:
            x = np.arange(len(tabela)) 
            width = 0.25  

            plt.bar(x-width/2, tabela['language'],width, label = 'Language')
            plt.bar(x + width/2, tabela['wiki'],width, label = 'Wiki')
            plt.xlabel('Słowa')
            plt.ylabel('Częstotliwość podzielona przez najczęstsze słowo')
            plt.title('Porównanie częstotliwości słów')
            plt.xticks(x, tabela.index)
            plt.legend()
            plt.savefig(chart)

>>>>>>> Stashed changes
    def auto_count_words(self, n: int, t: float, Fraza: str = ''):
        if Fraza != '':
            self.set_by_fraza(Fraza)
        
        visited_links = []
        przeszukanie(self.URL, n, visited_links, t)
<<<<<<< Updated upstream
        print(visited_links)
        for i in visited_links:
            counting(i)
=======

    def remove(self):
        os.remove('word-counts.json')
>>>>>>> Stashed changes
