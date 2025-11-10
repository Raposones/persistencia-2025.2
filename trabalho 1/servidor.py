import csv
import json
import threading
from statistics import mean
import os
from flask import Flask, jsonify, request
from flask_cors import CORS

app = Flask(__name__)
CORS(app)  # Permite requisições de diferentes origens

# Obtém o diretório do arquivo servidor.py
DIRETORIO_ATUAL = os.path.dirname(os.path.abspath(__file__))
# Define o caminho completo para produtos.csv
ARQUIVO = os.path.join(DIRETORIO_ATUAL, 'produtos.csv')
ARQUIVO_JSON = os.path.join(DIRETORIO_ATUAL, 'produtos.json')

lock = threading.Lock()

print(f"Inicializando servidor... Arquivo de dados: {ARQUIVO}")

# Função para garantir que o CSV existe
def inicializar_csv():
    try:
        with open(ARQUIVO, 'x', newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            writer.writerow(['id', 'nome', 'preco'])
    except FileExistsError:
        try:
            with open(ARQUIVO, 'r', newline='', encoding='utf-8') as f:
                primeira_linha = f.readline().strip()
                if not primeira_linha:
                    with open(ARQUIVO, 'w', newline='', encoding='utf-8') as f:
                        writer = csv.writer(f)
                        writer.writerow(['id', 'nome', 'preco'])
                else:
                    pass  # Arquivo existe e está correto
        except Exception as e:
            print(f"Erro ao verificar arquivo existente: {str(e)}")
    except Exception as e:
        print(f"Erro ao inicializar arquivo: {str(e)}")
        
def csv_para_json(arq_csv, arq_json):
    data = []
    with open(arq_csv, mode='r', newline='', encoding='utf-8') as csvfile:
        csv_reader = csv.DictReader(csvfile)
        for row in csv_reader:
            data.append(row)

    with open(arq_json, mode='w', encoding='utf-8') as jsonfile:
        json.dump(data, jsonfile, indent=4)


def adicionar_produto(id, nome, preco):
    with lock:
        with open(ARQUIVO, 'a', newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            writer.writerow([id, nome, preco])


def ler_produtos():
    with lock:
        produtos = []
        try:
            with open(ARQUIVO, newline='', encoding='utf-8') as f:
                reader = csv.DictReader(f)
                for linha in reader:
                    produtos.append({
                        'id': int(linha['id']),
                        'nome': linha['nome'],
                        'preco': float(linha['preco'])
                    })
        except FileNotFoundError:
            print(f"Erro: Arquivo {ARQUIVO} não encontrado")
            inicializar_csv()  # Tenta criar o arquivo se não existir
        except Exception as e:
            print(f"Erro ao ler arquivo: {str(e)}")
        return produtos


def produto_mais_caro():
    produtos = ler_produtos()
    if not produtos:
        return None
    return max(produtos, key=lambda p: p['preco'])


def produto_mais_barato():
    produtos = ler_produtos()
    if not produtos:
        return None
    return min(produtos, key=lambda p: p['preco'])


def media_precos():
    produtos = ler_produtos()
    if not produtos:
        return 0
    return mean([p['preco'] for p in produtos])


def produtos_acima_media():
    produtos = ler_produtos()
    if not produtos:
        return []
    m = media_precos()
    return [p for p in produtos if p['preco'] >= m]


def produtos_abaixo_media():
    produtos = ler_produtos()
    if not produtos:
        return []
    m = media_precos()
    return [p for p in produtos if p['preco'] < m]

# Rotas da API
@app.route('/produtos', methods=['GET'])
def get_produtos():
    return jsonify(ler_produtos())

@app.route('/produtos', methods=['POST'])
def post_produto():
    data = request.json
    adicionar_produto(data['id'], data['nome'], data['preco'])
    csv_para_json(ARQUIVO, ARQUIVO_JSON)
    return jsonify({"message": "Produto adicionado com sucesso"})

@app.route('/produtos/mais-caro', methods=['GET'])
def get_mais_caro():
    return jsonify(produto_mais_caro())

@app.route('/produtos/mais-barato', methods=['GET'])
def get_mais_barato():
    return jsonify(produto_mais_barato())

@app.route('/produtos/media', methods=['GET'])
def get_media():
    return jsonify({"media": media_precos()})

@app.route('/produtos/acima-media', methods=['GET'])
def get_acima_media():
    return jsonify(produtos_acima_media())

@app.route('/produtos/abaixo-media', methods=['GET'])
def get_abaixo_media():
    return jsonify(produtos_abaixo_media())

if __name__ == '__main__':
    inicializar_csv()
    csv_para_json(ARQUIVO, ARQUIVO_JSON)
    app.run(port=5000)