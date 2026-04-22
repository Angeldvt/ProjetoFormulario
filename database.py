import psycopg2
from config import db_config

def conectar():
    return psycopg2.connect(**db_config)

def inserir_pessoas(dados: dict):
    sql = """INSERT INTO pessoas (nome, cargo, idade, experiencia, nota1, nota2, nota3)
        VALUES (%(nome)s, %(cargo)s, %(idade)s, %(experiencia)s, %(nota1)s, %(nota2)s, %(nota3)s)"""
    with conectar() as conn:
        with conn.cursor() as cur:
            cur.execute(sql,dados)

def listar_pessoas():
    with conectar() as conn:
        with conn.cursor() as cur:
            cur.execute('SELECT * FROM pessoas ORDER BY nome')
            return cur.fetchall()

def apagar_pessoa():
    with conectar() as conn:
        with conn.cursor() as cur:
            cur.execute('DELETE FROM pessoas')