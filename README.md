# 🛡️ AuthSecurity: Estudo de Autenticação em Python

<p align="center">
  <img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python" />
  <img src="https://img.shields.io/badge/SQLite-003B57?style=for-the-badge&logo=sqlite&logoColor=white" alt="SQLite" />
  <img src="https://img.shields.io/badge/Security-Locked-green?style=for-the-badge" alt="Security" />
</p>

> **Projeto Acadêmico:** Desenvolvimento de um sistema de autenticação multicamadas para a disciplina de Segurança de Sistemas (7º Semestre). O foco é a análise de vulnerabilidades em diferentes métodos de armazenamento e a implementação de defesas contra ataques de força bruta.

---

## 📂 Estrutura do Projeto

O repositório está organizado por módulos que representam a evolução da maturidade de segurança:

| Arquivo | Descrição | Nível de Segurança | Status |
| :--- | :--- | :---: | :---: |
| `database.py` | Inicialização do schema SQLite3 e tabelas. | - | ⚙️ |
| `auth_plain.py` | Armazenamento em **Texto Claro** (Exposição total). | Nulo | ❌ |
| `auth_md5.py` | Hash simples (MD5) - Vulnerável a Rainbow Tables. | Baixo | ⚠️ |
| `auth_salt.py` | Hash SHA-256 com Salt aleatório por usuário. | Médio | ✅ |
| `auth_bcrypt.py` | **Padrão Recomendado** (Bcrypt + Lockout System). | Alto | 🛡️ |
| `attack_tests.py` | Script de simulação de ataque de dicionário. | Teste | 🧪 |

---

## 🛠️ Tecnologias e Bibliotecas

* **Linguagem:** Python 3.10+
* **Database:** SQLite3 (Persistência local)
* **Criptografia:** `bcrypt` (Algoritmo de hashing adaptável)
* **Regex:** Módulo `re` para validação de políticas de senha forte.

---

## 🚀 Como Executar

### 1. Preparação do Ambiente
É necessário instalar a biblioteca `bcrypt` para o funcionamento do módulo avançado:
```bash
pip install bcrypt