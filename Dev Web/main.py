from wsgiref.simple_server import make_server 

def aplication(environ, start_response):
    produtos = [
        {"nome" : 'Notebook', 'preco' : 1000},
        {"nome" : 'Computador', 'preco' : 4999},
        {"nome" : 'celular', 'preco' : 3435},
    ]

    linhas_html = ''
    for produto in produtos:
        linhas_html += f'<li>{produto["nome"]} - R${produto["preco"]}</li>'

    start_response('200 OK', [('Content-Type','text/html;charset=utf-8')])
    with open('index.html', 'r', encoding='utf-8') as file:
        html = file.read()
    
    html_final = html.replace(f'{{PRODUTOS}}', linhas_html)
    return [html_final.encode('utf-8')]


make_server('', 5000, aplication).serve_forever()