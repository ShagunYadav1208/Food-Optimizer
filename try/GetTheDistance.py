from bs4 import BeautifulSoup
import requests
import webbrowser
import re

# user_input = input("Where you want to go: ")
# words = user_input.split()
# search = 'https://www.google.com/maps/dir/28.7084644,77.2628643/'
# for word in words:
#     search += (str(word)) + '+'
# webbrowser.open(search)

def query(user_query):
        print("Everything is Fine")
        flag = 0
        words = user_query.split()
        search = ""
        for word in words:
            search += (str(word)) + '+'
        print(search)
        URL = "https://www.google.com/search?q=from+28.7084644%2C77.2628643+to+" + search

        headers = {
        'User-Agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/117.0.0.0 Safari/537.36'
        }

        page = requests.get(URL, headers=headers)
        soup = BeautifulSoup(page.content, 'html.parser')
        try:
            result = soup.find(id ='exp0').get_text()
        except Exception as e:
            flag = 1
        if flag == 1:
            flag = 0
            try:
                result = soup.find(id ='exp1').get_text()
            except Exception as e:
                flag = 1
        if flag == 1:
            flag = 0
            try:
                result = soup.find(class_='UgZKXd clearfix yYG3jf').get_text()
            except Exception as e:
                flag = 1
                print("Error")
        index1 = result.find('(')
        index2 = result.find(')')
        print(result[index1 + 1:index2])

def search():
        user_query = input("Where you want to go: ")
        query(user_query)

search()