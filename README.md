# Instruções

## Instalação 
1. Clonar diretório https://github.com/kizumba/rotalivre.git
2. Criar venv python -m venv venv
3. Ativar venv 
4. rodar pip install -r requirements.txt
5. rodar python manage.py migrate
6. rodar python manage.py createsuperuser
7. rodar python manage.py runserver

## Fluxo
Criar Município -> Alíquota -> Empresa -> Colaboradores -> Depósito

## Problemas

1. Empresas podem editar seus usuários.