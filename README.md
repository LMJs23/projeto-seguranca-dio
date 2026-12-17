# Projeto de Segurança Ofensiva e Defesa com Python

Projeto prático desenvolvido para o desafio da DIO com simulações educacionais de **Ransomware** e **Keylogger** em Python, além da documentação de estratégias de **prevenção e defesa** em ambiente controlado.

> ⚠️ **Aviso Educacional:** Este projeto tem fins **exclusivamente educacionais e de estudo em segurança da informação**. Os scripts devem ser executados apenas em ambiente controlado, máquinas virtuais (VMs) ou pastas de teste isoladas.

---

## 📌 Visão Geral e Simulações

* **Ransomware Simulado (`ransomware_sim.py`):** Simula a geração e o uso de chave simétrica (`Fernet`), criptografia e descriptografia de arquivos de teste isolados e exibição de mensagem de resgate simulada.
* **Keylogger Simulado (`keylogger_demo.py`):** Simula a captura de teclas em arquivo `.txt`, conceitos de furtividade/execução discreta e envio automatizado por e-mail (`smtplib`) utilizando variáveis de ambiente (sem credenciais reais expostas no código).

---

## 📂 Estrutura do Repositório

* `ransomware_sim.py` — Script de simulação de ransomware em ambiente de teste.
* `keylogger_demo.py` — Script de simulação de keylogger com log em `.txt` e envio por e-mail.
* `requirements.txt` — Dependências do projeto (`cryptography`, `pynput`).
* `.gitignore` — Arquivos e pastas ignorados no controle de versão.
* `images/` *(opcional)* — Capturas de tela dos testes em ambiente controlado.

---

## ▶️ Como Executar em Ambiente Controlado

```bash
git clone [https://github.com/LMJs23/projeto-seguranca-dio.git](https://github.com/LMJs23/projeto-seguranca-dio.git)
cd projeto-seguranca-dio
python -m venv .venv
source .venv/bin/activate # No Windows: .venv\Scripts\Activate.ps1
pip install -r requirements.txt
