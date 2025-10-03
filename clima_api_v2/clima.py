import os
import requests
from unidecode import unidecode
try:
    from dotenv import load_dotenv
    load_dotenv()
except Exception:
    pass

# Você pode definir a chave via variável de ambiente OWM_API_KEY
API_KEY = os.getenv("OWM_API_KEY", "fe1af8b6620002270703b1429c27565c")

def _sanitize_city(cidade: str) -> str:
    # Remove acentos e espaços extras
    return unidecode(cidade).strip()

def _get_json(url: str, params: dict, timeout: int = 15):
    """Faz GET e retorna (status_code, json|None, raw_text). Tolerante a proxy/HTML."""
    try:
        resp = requests.get(url, params=params, timeout=timeout)
        # Tenta decodificar JSON de forma segura
        try:
            data = resp.json()
        except Exception:
            data = None
        return resp.status_code, data, resp.text
    except requests.exceptions.ProxyError as e:
        return 407, None, f"ProxyError: {e}"
    except requests.exceptions.RequestException as e:
        return 0, None, f"Network error: {e}"

def coletar_previsao(cidade: str) -> dict:
    """
    Coleta clima atual e chance de chuva próxima (POP) usando OpenWeatherMap.
    Retorna dicionário com dados ou erro detalhado.
    """
    if not API_KEY or API_KEY == "":
        return {"Erro": "API key ausente. Defina OWM_API_KEY no ambiente ou edite clima.py."}

    cidade_q = _sanitize_city(cidade)
    base_params = {"q": cidade_q, "appid": API_KEY, "lang": "pt_br", "units": "metric"}

    # Clima atual
    sc, data, raw = _get_json("https://api.openweathermap.org/data/2.5/weather", base_params)
    if sc != 200 or not data:
        return {"Erro": f"Falha ao consultar clima atual (status {sc})", "Detalhe": raw[:800]}

    out = {
        "Cidade": data.get("name", cidade_q),
        "Clima": data.get("weather", [{}])[0].get("description", "—").capitalize(),
        "Temperatura Atual": f"{round(data.get('main', {}).get('temp', 0))} °C" if data.get("main") else "—",
        "Temp. Máxima": f"{round(data.get('main', {}).get('temp_max', 0))} °C" if data.get("main") else "—",
        "Temp. Mínima": f"{round(data.get('main', {}).get('temp_min', 0))} °C" if data.get("main") else "—",
        "Umidade": f"{data.get('main', {}).get('humidity', '—')}%" if data.get("main") else "—",
        "Chance de Chuva (próx. 3h)": "Indisponível",
    }

    # Previsão para obter POP (prob. de precipitação) nas próximas 3 horas
    sc2, data2, raw2 = _get_json("https://api.openweathermap.org/data/2.5/forecast", base_params)
    if sc2 == 200 and data2 and data2.get("list"):
        pop = data2["list"][0].get("pop")
        if pop is not None:
            out["Chance de Chuva (próx. 3h)"] = f"{round(pop * 100)}%"
    else:
        out["Chance de Chuva (próx. 3h)"] = "Indisponível"

    return out
