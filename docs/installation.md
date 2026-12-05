# Instalação no Android com Termux

1. Instale o Termux de uma fonte confiável.
2. No Termux, execute:
```bash
pkg update && pkg upgrade
pkg install python git
```
3. Clone o repositório:
```bash
git clone https://github.com/SEU-USUARIO/MTZ-SERVER.git
cd MTZ-SERVER
```
4. Prepare o ambiente:
```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```
5. Configure:
```bash
cp .env.example .env
nano .env
```
Troque `COLOQUE_UMA_CHAVE_LONGA_AQUI` por uma chave privada. Nunca publique `.env`.
6. Inicie:
```bash
bash scripts/startup.sh
```
7. Teste no navegador do próprio celular:
- `http://127.0.0.1:8000/`
- `http://127.0.0.1:8000/health`
- `http://127.0.0.1:8000/docs`

A rota `/api/status` exige o cabeçalho `X-API-Key`.

O Android pode encerrar processos em segundo plano; esta versão não garante disponibilidade 24/7.
