-- =============================================================
-- SISTEMA DE GESTÃO - CLÍNICA VETERINÁRIA E PETSHOP
-- Script DDL - Criação do Banco de Dados e Tabelas
-- Compatível com MySQL / Aiven Cloud
-- =============================================================

-- Criação do banco (executar manualmente se necessário)
-- CREATE DATABASE IF NOT EXISTS clinica_vet;
-- USE clinica_vet;

-- =============================================================
-- TABELA: cliente
-- Armazena os tutores dos animais
-- =============================================================
CREATE TABLE IF NOT EXISTS cliente (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nome VARCHAR(150) NOT NULL,
    telefone VARCHAR(20),
    email VARCHAR(150)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- =============================================================
-- TABELA: veterinario
-- Armazena os profissionais veterinários
-- =============================================================
CREATE TABLE IF NOT EXISTS veterinario (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nome VARCHAR(150) NOT NULL,
    crmv VARCHAR(20) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- =============================================================
-- TABELA: pet
-- Armazena os animais vinculados a um cliente (tutor)
-- FK: cliente_id referencia cliente.id
-- ON DELETE CASCADE: se o cliente for removido, seus pets também são
-- =============================================================
CREATE TABLE IF NOT EXISTS pet (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nome VARCHAR(100) NOT NULL,
    especie VARCHAR(50) NOT NULL,
    raca VARCHAR(80),
    cliente_id INT NOT NULL,
    FOREIGN KEY (cliente_id) REFERENCES cliente(id) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- =============================================================
-- TABELA: consulta
-- Registra o agendamento/atendimento veterinário
-- FKs: cliente_id, pet_id, veterinario_id
-- ON DELETE CASCADE: remoção em cascata
-- =============================================================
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
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;
