import requests
from time import time


def get_file(url):
    r = requests.get(url)
    return r

def write_file(response, filename):
    
    with open(filename, 'wb') as file:
        file.write(response.content)

def main():
    t0 = time()
    url = f'https://placeholder.apptor.studio/200/200/product1.png'
    for i in range(10):
        filename = f'product{i}.png'
        write_file(get_file(url), filename)
    print(time()- t0)

if __name__ == '__main__':
    main()



    