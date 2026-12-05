1. Criar a pasta do projeto:


bash
mkdir meu_projeto
cd meu_projeto


2. Criar o ambiente virtual:


bash
python -m venv .venv


3. Ativar o ambiente:


bash
source .venv/bin/activate


4. Instalar as bibliotecas necessárias:


bash
pip install requests pandas


5. Desenvolver sua aplicação:


python
import requests
import pandas as pd

print("Meu projeto Python está funcionando!")


6. Salvar as dependências:


bash
pip freeze > requirements.txt


7. Ao terminar:


bash
deactivate