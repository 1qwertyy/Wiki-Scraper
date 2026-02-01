import requests
from bs4 import BeautifulSoup
from time import sleep
import json
import re
import os

WIKI = 'https://bulbapedia.bulbagarden.net/wiki/Main_PAGE'

def is_it_wiki(Wiki: BeautifulSoup) -> bool:
    tag = Wiki.find("meta", attrs={"name": "generator"})
    return tag['content'].startswith('MediaWiki')

def html_from_url(URL):
     return BeautifulSoup(requests.get(URL).text, 'html.parser')
def url_from_html(Parser):
     return Parser.find('link', attrs = {'rel': 'canonical'})['href']
     

<<<<<<< Updated upstream

=======
>>>>>>> Stashed changes
def set_info(Fraza: str = '', Wiki: str = None, URL: str = WIKI,
              USE_LOCAL_FILE: bool = False):
    if USE_LOCAL_FILE:
        with open(Wiki, 'r') as file:
            Wiki = file.read()
        Wiki = BeautifulSoup(Wiki, 'html.parser')
        URL = url_from_html(Wiki)
        Fraza = URL.rsplit('/',1)[1]
        if is_it_wiki(Wiki):
                return Wiki, URL, Fraza
        else: raise Exception('Nie podano wiki')
    elif Wiki == None and URL != '' and Fraza == '':
        Wiki = html_from_url(URL)
        Fraza = URL.rsplit('/',1)[1]
        if is_it_wiki(Wiki):
                return Wiki, URL, Fraza
        else: raise Exception('Nie podano wiki') 
    elif Wiki == None and URL != '' and Fraza != '':
            URL = URL.rsplit('/',1)[0] + '/' + Fraza
            Wiki = html_from_url(URL)
            if is_it_wiki(Wiki):
                return Wiki, URL, Fraza
            else: raise Exception('Nie podano wiki') 
    else: raise Exception('Zle kombinacja argumentow')
        
def counting(URL):
        soup = html_from_url(URL)
<<<<<<< Updated upstream
        Fraza = URL.rsplit('/',1)[1]
        text = soup.find(id = 'mw-content-text').text 
        text = re.findall(r"[^\W\d_]+(?:'[^\W\d_]+)?", text, flags=re.UNICODE) #to poprawic te chinski trzeba
        words = {}
        if os.path.exists(Fraza + '.json'):
            with open(Fraza + '.json', 'r') as file:
=======
        text = soup.find(id = 'mw-content-text').text 
        text = re.findall(r"[^\W\d_]+(?:'[^\W\d_]+)?", text, flags=re.UNICODE)
        text = [a.lower() for a in text]
        words = {}
        if os.path.exists('word-counts.json'):
            with open('word-counts.json', 'r') as file:
>>>>>>> Stashed changes
                words = json.load(file)
        for i in text:
            if (words.get(i) != None):
                words[i] += 1
            else:
                words[i] = 1
<<<<<<< Updated upstream
        with open(Fraza + '.json', 'w') as file:
            json.dump(words, file)
=======
        with open('word-counts.json', 'w') as file:
            json.dump(words, file, ensure_ascii=False)
>>>>>>> Stashed changes

def generate_list_of_links(Parser: BeautifulSoup, t):
     sleep(t)
     body = Parser.find(id="mw-content-text")
     list_of_all_links = body.find_all('a')
     list_of_links = []
     not_to_start_with = [
          '/wiki/Help:',
          '/wiki/File:',
          '/wiki/Special:',
          '/wiki/Category:',
          '/wiki/Template:'
     ]
     for i in list_of_all_links:
          if (i.get('href') and i.get('href')[0:6] == '/wiki/' 
                    and all(word not in i.get('href')for word in not_to_start_with)):
               url = url_from_html(Parser)
               list_of_links.append(url[:url.rfind('/wiki')]+i.get('href')) 
<<<<<<< Updated upstream
     print(list_of_links, '\n')
     return list_of_links
()
=======
     return list_of_links

>>>>>>> Stashed changes
def przeszukanie(URL: str, n: int, visited_links: list, t: float = 0.1):
     if n == 0 or URL in visited_links:
          return None
     elif n > 0:
          for i in generate_list_of_links(html_from_url(URL), t):
               visited_links.append(URL)
<<<<<<< Updated upstream
=======
               counting(URL)
>>>>>>> Stashed changes
               URL = i
               przeszukanie(URL, n - 1, visited_links, t)
      


          


