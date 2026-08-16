"""
Sistema de Gestão - Clínica Veterinária e Petshop
Aplicação Flask com MySQL (Aiven Cloud)
"""

import os
from flask import Flask, render_template, request, redirect, url_for, flash
import mysql.connector
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)
app.secret_key = os.getenv('SECRET_KEY', 'chave_dev_local')


# =============================================================
# CONEXÃO COM O BANCO DE DADOS (AIVEN MYSQL)
# =============================================================
def get_db_connection():
    """Cria e retorna uma conexão com o MySQL da Aiven."""
    conn = mysql.connector.connect(
        host=os.getenv('DB_HOST', 'localhost'),
        port=int(os.getenv('DB_PORT', 3306)),
        user=os.getenv('DB_USER', 'root'),
        password=os.getenv('DB_PASSWORD', ''),
        database=os.getenv('DB_NAME', 'clinica_vet'),
        ssl_disabled=False  # Aiven exige SSL
    )
    return conn


# =============================================================
# ROTA: PÁGINA INICIAL
# =============================================================
@app.route('/')
def index():
    return render_template('index.html')


# =============================================================
# ROTA: SETUP DO BANCO DE DADOS (cria tabelas automaticamente)
# =============================================================
@app.route('/setup-db')
def setup_db():
    """Cria as tabelas no banco de dados MySQL da Aiven."""
    try:
        conn = get_db_connection()
        cursor = conn.cursor()

        # Tabela cliente
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS cliente (
                id INT AUTO_INCREMENT PRIMARY KEY,
                nome VARCHAR(150) NOT NULL,
                telefone VARCHAR(20),
                email VARCHAR(150)
            ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4
        """)

        # Tabela veterinario
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS veterinario (
                id INT AUTO_INCREMENT PRIMARY KEY,
                nome VARCHAR(150) NOT NULL,
                crmv VARCHAR(20) NOT NULL
            ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4
        """)

        # Tabela pet
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS pet (
                id INT AUTO_INCREMENT PRIMARY KEY,
                nome VARCHAR(100) NOT NULL,
                especie VARCHAR(50) NOT NULL,
                raca VARCHAR(80),
                cliente_id INT NOT NULL,
                FOREIGN KEY (cliente_id) REFERENCES cliente(id) ON DELETE CASCADE
            ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4
        """)

        # Tabela consulta
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS consulta (
                id INT AUTO_INCREMENT PRIMARY KEY,
                data_consulta DATETIME NOT NULL,
                diagnostico TEXT,
                cliente_id INT NOT NULL,
                pet_id INT NOT NULL,
                veterinario_id INT NOT NULL,
                FOREIGN KEY (cliente_id) REFERENCES cliente(id) ON DELETE CASCADE,
                FOREIGN KEY (pet_id) REFERENCES pet(id) ON DELETE CASCADE,
                FOREIGN KEY (veterinario_id) REFERENCES veterinario(id) ON DELETE CASCADE
            ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4
        """)

        conn.commit()
        cursor.close()
        conn.close()

        flash('✅ Banco de dados configurado com sucesso! Tabelas criadas.', 'success')
    except Exception as e:
        flash(f'❌ Erro ao configurar banco: {str(e)}', 'danger')

    return redirect(url_for('index'))


# =============================================================
# CRUD: CLIENTES
# =============================================================
@app.route('/clientes', methods=['GET', 'POST'])
def clientes():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)

    if request.method == 'POST':
        nome = request.form['nome']
        telefone = request.form['telefone']
        email = request.form['email']
        cursor.execute(
            "INSERT INTO cliente (nome, telefone, email) VALUES (%s, %s, %s)",
            (nome, telefone, email)
        )
        conn.commit()
        flash('✅ Cliente cadastrado com sucesso!', 'success')
        cursor.close()
        conn.close()
        return redirect(url_for('clientes'))

    cursor.execute("SELECT * FROM cliente ORDER BY nome")
    lista = cursor.fetchall()
    cursor.close()
    conn.close()
    return render_template('clientes.html', clientes=lista)


@app.route('/clientes/excluir/<int:id>')
def excluir_cliente(id):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM cliente WHERE id = %s", (id,))
    conn.commit()
    cursor.close()
    conn.close()
    flash('🗑️ Cliente removido com sucesso.', 'warning')
    return redirect(url_for('clientes'))


# =============================================================
# CRUD: VETERINÁRIOS
# =============================================================
@app.route('/veterinarios', methods=['GET', 'POST'])
def veterinarios():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)

    if request.method == 'POST':
        nome = request.form['nome']
        crmv = request.form['crmv']
        cursor.execute(
            "INSERT INTO veterinario (nome, crmv) VALUES (%s, %s)",
            (nome, crmv)
        )
        conn.commit()
        flash('✅ Veterinário cadastrado com sucesso!', 'success')
        cursor.close()
        conn.close()
        return redirect(url_for('veterinarios'))

    cursor.execute("SELECT * FROM veterinario ORDER BY nome")
    lista = cursor.fetchall()
    cursor.close()
    conn.close()
    return render_template('veterinarios.html', veterinarios=lista)


@app.route('/veterinarios/excluir/<int:id>')
def excluir_veterinario(id):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM veterinario WHERE id = %s", (id,))
    conn.commit()
    cursor.close()
    conn.close()
    flash('🗑️ Veterinário removido com sucesso.', 'warning')
    return redirect(url_for('veterinarios'))


# =============================================================
# CRUD: PETS
# =============================================================
@app.route('/pets', methods=['GET', 'POST'])
def pets():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)

    if request.method == 'POST':
        nome = request.form['nome']
        especie = request.form['especie']
        raca = request.form['raca']
        cliente_id = request.form['cliente_id']
        cursor.execute(
            "INSERT INTO pet (nome, especie, raca, cliente_id) VALUES (%s, %s, %s, %s)",
            (nome, especie, raca, cliente_id)
        )
        conn.commit()
        flash('✅ Pet cadastrado com sucesso!', 'success')
        cursor.close()
        conn.close()
        return redirect(url_for('pets'))

    cursor.execute("""
        SELECT pet.*, cliente.nome AS nome_cliente
        FROM pet
        INNER JOIN cliente ON pet.cliente_id = cliente.id
        ORDER BY pet.nome
    """)
    lista = cursor.fetchall()

    cursor.execute("SELECT id, nome FROM cliente ORDER BY nome")
    clientes_lista = cursor.fetchall()

    cursor.close()
    conn.close()
    return render_template('pets.html', pets=lista, clientes=clientes_lista)


@app.route('/pets/excluir/<int:id>')
def excluir_pet(id):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM pet WHERE id = %s", (id,))
    conn.commit()
    cursor.close()
    conn.close()
    flash('🗑️ Pet removido com sucesso.', 'warning')
    return redirect(url_for('pets'))


# =============================================================
# CRUD: CONSULTAS (AGENDAMENTO)
# =============================================================
@app.route('/consultas', methods=['GET', 'POST'])
def consultas():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)

    if request.method == 'POST':
        data_consulta = request.form['data_consulta']
        diagnostico = request.form['diagnostico']
        cliente_id = request.form['cliente_id']
        pet_id = request.form['pet_id']
        veterinario_id = request.form['veterinario_id']
        cursor.execute(
            """INSERT INTO consulta (data_consulta, diagnostico, cliente_id, pet_id, veterinario_id)
               VALUES (%s, %s, %s, %s, %s)""",
            (data_consulta, diagnostico, cliente_id, pet_id, veterinario_id)
        )
        conn.commit()
        flash('✅ Consulta agendada com sucesso!', 'success')
        cursor.close()
        conn.close()
        return redirect(url_for('consultas'))

    cursor.execute("""
        SELECT consulta.*, cliente.nome AS nome_cliente,
               pet.nome AS nome_pet, veterinario.nome AS nome_vet
        FROM consulta
        INNER JOIN cliente ON consulta.cliente_id = cliente.id
        INNER JOIN pet ON consulta.pet_id = pet.id
        INNER JOIN veterinario ON consulta.veterinario_id = veterinario.id
        ORDER BY consulta.data_consulta DESC
    """)
    lista = cursor.fetchall()

    cursor.execute("SELECT id, nome FROM cliente ORDER BY nome")
    clientes_lista = cursor.fetchall()

    cursor.execute("SELECT id, nome FROM pet ORDER BY nome")
    pets_lista = cursor.fetchall()

    cursor.execute("SELECT id, nome FROM veterinario ORDER BY nome")
    vets_lista = cursor.fetchall()

    cursor.close()
    conn.close()
    return render_template('consultas.html', consultas=lista,
                           clientes=clientes_lista, pets=pets_lista,
                           veterinarios=vets_lista)


@app.route('/consultas/excluir/<int:id>')
def excluir_consulta(id):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM consulta WHERE id = %s", (id,))
    conn.commit()
    cursor.close()
    conn.close()
    flash('🗑️ Consulta removida com sucesso.', 'warning')
    return redirect(url_for('consultas'))


# =============================================================
# RELATÓRIOS: INNER JOIN com 4 tabelas
# =============================================================
@app.route('/relatorios')
def relatorios():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("""
        SELECT
            consulta.id AS consulta_id,
            consulta.data_consulta,
            consulta.diagnostico,
            cliente.nome AS nome_cliente,
            cliente.telefone AS telefone_cliente,
            pet.nome AS nome_pet,
            pet.especie,
            pet.raca,
            veterinario.nome AS nome_veterinario,
            veterinario.crmv
        FROM consulta
        INNER JOIN cliente ON consulta.cliente_id = cliente.id
        INNER JOIN pet ON consulta.pet_id = pet.id
        INNER JOIN veterinario ON consulta.veterinario_id = veterinario.id
        ORDER BY consulta.data_consulta DESC
    """)
    relatorio = cursor.fetchall()

    cursor.close()
    conn.close()
    return render_template('relatorios.html', relatorio=relatorio)


# =============================================================
# INICIALIZAÇÃO
# =============================================================
if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=int(os.getenv('PORT', 5000)))
