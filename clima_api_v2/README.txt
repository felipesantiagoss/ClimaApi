Projeto: clima_api_v2 (OpenWeatherMap)
--------------------------------------
1) Crie uma conta em https://openweathermap.org/ e copie sua API Key.
2) No Windows (PowerShell), você pode salvar a chave como variável de ambiente:
     setx OWM_API_KEY "SUA_CHAVE_AQUI"
   Feche e reabra o VS Code após esse comando.
   OU edite o arquivo .env (copie .env.example para .env) e coloque sua chave:
     OWM_API_KEY=SEU_VALOR
3) Instale dependências:
     pip install -r requirements.txt
4) Rode:
     python main.py
5) Digite a cidade (com ou sem acento). Ex: "Brasília", "Sao Paulo", "Rio de Janeiro".

Observações:
- O campo "Chance de Chuva (próx. 3h)" vem do endpoint de previsão (/forecast) via POP (probability of precipitation).
- Caso sua rede tenha proxy e a resposta não seja JSON, o programa mostrará o conteúdo bruto para depuração.
