# MTZ SERVER

Projeto inicial para transformar um Android (LG K22) em um pequeno servidor de aplicações Python.

## O que esta versão faz
- API HTTP com FastAPI.
- Rota pública `/health` para verificar se o serviço está vivo.
- Rota protegida `/api/status` com informações básicas do aparelho/processo.
- Registro simples de inicialização em SQLite.
- Configuração por variáveis de ambiente.

> Um celular Android não substitui uma VPS: rede, economia de bateria e limites do Android podem interromper serviços.

## Instalação no Termux
```bash
pkg update && pkg upgrade
pkg install python git
git clone https://github.com/SEU-USUARIO/MTZ-SERVER.git
cd MTZ-SERVER
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
```
Edite `.env` e substitua `COLOQUE_UMA_CHAVE_LONGA_AQUI` por uma chave privada. Nunca publique esse arquivo.

Inicie:
```bash
bash scripts/startup.sh
```
A API ficará em `http://127.0.0.1:8000`.

## Rotas
- `GET /` — apresentação.
- `GET /health` — verificação simples.
- `GET /api/status` — status detalhado, exige `X-API-Key`.
- `GET /api/events` — últimos eventos, exige `X-API-Key`.

Exemplo:
```bash
curl -H "X-API-Key: SUA_CHAVE" http://127.0.0.1:8000/api/status
```

## GitHub
```bash
git init
git add .
git commit -m "Initial MTZ SERVER"
git branch -M main
git remote add origin https://github.com/SEU-USUARIO/MTZ-SERVER.git
git push -u origin main
```

## Segurança
- `.env` está no `.gitignore`.
- Nunca coloque tokens ou senhas no código.
- Não exponha a API diretamente à internet.
- Não use papelão para operação contínua.
- Mantenha carregador e fontes em local ventilado e acessível.
