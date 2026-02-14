import sqlite3
import os

# apaga banco antigo (evita conflitos)
if os.path.exists("banco.db"):
    os.remove("banco.db")

# cria banco novo
conexao = sqlite3.connect("banco.db")
cursor = conexao.cursor()

# ativar foreign key
cursor.execute("PRAGMA foreign_keys = ON")

# criar tabelas
cursor.executescript("""

CREATE TABLE departamentos (
    id_departamento INTEGER PRIMARY KEY AUTOINCREMENT,
    nome TEXT NOT NULL
);

CREATE TABLE Gestores (
    id_gestor INTEGER PRIMARY KEY AUTOINCREMENT,
    Nome TEXT NOT NULL,
    Email TEXT,
    id_departamento INTEGER,
    FOREIGN KEY (id_departamento) REFERENCES departamentos(id_departamento)
);

CREATE TABLE funcionarios (
    id_funcionario INTEGER PRIMARY KEY AUTOINCREMENT,
    nome TEXT NOT NULL,
    email TEXT,
    cargo TEXT,
    salario REAL,
    gestor_id INTEGER,
    departamento_id INTEGER,
    data_contratacao TEXT,
    FOREIGN KEY (gestor_id) REFERENCES Gestores(id_gestor),
    FOREIGN KEY (departamento_id) REFERENCES departamentos(id_departamento)
);

CREATE TABLE projetos (
    id_projeto INTEGER PRIMARY KEY AUTOINCREMENT,
    nome TEXT NOT NULL,
    gestor_id INTEGER,
    data_inicio TEXT,
    data_fim TEXT,
    FOREIGN KEY (gestor_id) REFERENCES Gestores(id_gestor)
);

CREATE TABLE funcionarios_projetos (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    funcionario_id INTEGER,
    projeto_id INTEGER,
    FOREIGN KEY (funcionario_id) REFERENCES funcionarios(id_funcionario),
    FOREIGN KEY (projeto_id) REFERENCES projetos(id_projeto)
);

""")

# inserir dados
cursor.executescript("""

INSERT INTO departamentos (nome) VALUES ('TI');
INSERT INTO departamentos (nome) VALUES ('DP');
INSERT INTO departamentos (nome) VALUES ('RH');
INSERT INTO departamentos (nome) VALUES ('Financeiro');
INSERT INTO departamentos (nome) VALUES ('Engenharia');

INSERT INTO Gestores (Nome, Email, id_departamento) VALUES ('Joãozinho', 'joao@empresa.com', 1);
INSERT INTO Gestores (Nome, Email, id_departamento) VALUES ('Rodriguinho', 'rodrigo@empresa.com', 2);
INSERT INTO Gestores (Nome, Email, id_departamento) VALUES ('Fernanda', 'fernanda@empresa.com', 3);
INSERT INTO Gestores (Nome, Email, id_departamento) VALUES ('Carlos', 'carlos@empresa.com', 4);

INSERT INTO funcionarios (nome, email, cargo, salario, gestor_id, departamento_id, data_contratacao)
VALUES ('Ana Silva', 'ana@empresa.com', 'Programador', 5000, 1, 1, '2024-01-10');

INSERT INTO funcionarios (nome, email, cargo, salario, gestor_id, departamento_id, data_contratacao)
VALUES ('Pedro Santos', 'pedro@empresa.com', 'Programador', 5200, 1, 1, '2024-02-15');

INSERT INTO funcionarios (nome, email, cargo, salario, gestor_id, departamento_id, data_contratacao)
VALUES ('Lucas Lima', 'lucas@empresa.com', 'Analista', 4000, 2, 2, '2023-11-20');

INSERT INTO funcionarios (nome, email, cargo, salario, gestor_id, departamento_id, data_contratacao)
VALUES ('Maria Souza', 'maria@empresa.com', 'Assistente', 3500, 2, 2, '2024-03-01');

INSERT INTO funcionarios (nome, email, cargo, salario, gestor_id, departamento_id, data_contratacao)
VALUES ('Juliana Alves', 'juliana@empresa.com', 'Analista RH', 4200, 3, 3, '2023-09-10');

INSERT INTO funcionarios (nome, email, cargo, salario, gestor_id, departamento_id, data_contratacao)
VALUES ('Rafael Costa', 'rafael@empresa.com', 'Contador', 4800, 4, 4, '2024-04-05');

INSERT INTO funcionarios (nome, email, cargo, salario, gestor_id, departamento_id, data_contratacao)
VALUES ('Bruno Ferreira', 'bruno@empresa.com', 'Engenheiro', 6000, 1, 5, '2023-08-18');

INSERT INTO projetos (nome, gestor_id, data_inicio, data_fim)
VALUES ('Sistema Interno', 1, '2024-01-01', '2024-06-01');

INSERT INTO projetos (nome, gestor_id, data_inicio, data_fim)
VALUES ('Novo Site', 2, '2024-02-01', '2024-07-01');

INSERT INTO projetos (nome, gestor_id, data_inicio, data_fim)
VALUES ('App Mobile', 1, '2024-03-01', '2024-08-01');

INSERT INTO funcionarios_projetos (funcionario_id, projeto_id) VALUES (1, 1);
INSERT INTO funcionarios_projetos (funcionario_id, projeto_id) VALUES (2, 1);
INSERT INTO funcionarios_projetos (funcionario_id, projeto_id) VALUES (3, 2);
INSERT INTO funcionarios_projetos (funcionario_id, projeto_id) VALUES (4, 2);
INSERT INTO funcionarios_projetos (funcionario_id, projeto_id) VALUES (7, 3);

""")

conexao.commit()
cursor.close()
conexao.close()

print("Banco criado com sucesso!")


# import sqlite3
# import pandas as pd

# conexao = sqlite3.connect("banco.db")

# df = pd.read_sql_query("SELECT * FROM departamentos ", conexao)

# df.to_csv("funcionarios.csv", index=False)

# conexao.close()



