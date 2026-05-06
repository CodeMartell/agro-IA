import pandas as pd
import time
import os
import requests
from datetime import datetime

CSV_FILE = "agrosense_dataset.csv"
INTERVALO_SEGUNDOS = 10

COLUNAS = [
    "timestamp_iso",
    "timestamp_unix",
    "device_id",
    "luz_percent",
    "solo_percent",
    "temperatura_c",
    "umidade_ar_percent",
    "irrigado",
    "needs_irrigation_label",
    "alerta_anomalia",
    "fonte"
]

LATITUDE = -3.1190
LONGITUDE = -60.0217

def classificar_horta(solo, temperatura, luz, umidade_ar, chance_chuva, chuva_mm):
    # excesso de agua
    if solo > 75:
        return "EXCESSO", "Solo com umidade muito alta. Evitar irrigacao para nao encharcar."

    # solo umido, mas ainda aceitavel
    if 60 < solo <= 75:
        return "UMIDO", "Solo bastante umido. Nao ha necessidade de irrigacao no momento."

    # faixa ideal calibrada com observacao real da horta
    if 37 <= solo <= 60:
        return "IDEAL", "Solo com umidade adequada para a horta no momento."

    # faixa de atencao
    if 30 <= solo < 37:
        if chance_chuva >= 70 or chuva_mm >= 5:
            return "ATENCAO", "Solo com leve queda de umidade, mas ha chuva prevista."
        return "ATENCAO", "Solo começando a secar. Monitorar proximas leituras."

    # faixa critica
    if solo < 30:
        if chance_chuva >= 70 or chuva_mm >= 5:
            return "CRITICO", "Solo seco, mas ha boa chance de chuva. Monitorar antes de agir."
        return "CRITICO", "Umidade do solo baixa. A horta precisa de irrigacao."

    # regras complementares ambientais
    if temperatura > 35 and solo < 40:
        return "ATENCAO", "Temperatura elevada e solo em queda de umidade. Acompanhar."

    if umidade_ar < 35:
        return "ATENCAO", "Umidade do ar baixa. O ambiente esta mais seco que o ideal."

    return "IDEAL", "Condicoes boas para a horta no momento."

def carregar_csv():
    if not os.path.exists(CSV_FILE):
        print(f"Arquivo '{CSV_FILE}' nao encontrado.")
        return None

    try:
        df = pd.read_csv(
            CSV_FILE,
            names=COLUNAS,
            header=0,
            on_bad_lines="skip"
        )

        if df.empty:
            print("O CSV existe, mas ainda nao possui dados validos.")
            return None

        return df

    except Exception as e:
        print(f"Erro ao ler CSV: {e}")
        return None

def obter_previsao_tempo():
    try:
        url = (
            "https://api.open-meteo.com/v1/forecast"
            f"?latitude={LATITUDE}"
            f"&longitude={LONGITUDE}"
            "&hourly=temperature_2m,relative_humidity_2m,precipitation_probability,precipitation"
            "&forecast_days=1"
            "&timezone=auto"
        )

        response = requests.get(url, timeout=10)
        response.raise_for_status()
        data = response.json()

        hourly = data.get("hourly", {})
        times = hourly.get("time", [])
        temps = hourly.get("temperature_2m", [])
        humidity = hourly.get("relative_humidity_2m", [])
        rain_prob = hourly.get("precipitation_probability", [])
        rain_mm = hourly.get("precipitation", [])

        if not times:
            return None

        agora = datetime.now().strftime("%Y-%m-%dT%H:00")

        indice = 0
        for i, t in enumerate(times):
            if t >= agora:
                indice = i
                break

        return {
            "hora_previsao": times[indice],
            "temperatura_prevista": temps[indice] if indice < len(temps) else None,
            "umidade_prevista": humidity[indice] if indice < len(humidity) else None,
            "chance_chuva": rain_prob[indice] if indice < len(rain_prob) else 0,
            "chuva_mm": rain_mm[indice] if indice < len(rain_mm) else 0,
        }

    except Exception as e:
        print(f"Erro ao consultar previsao do tempo: {e}")
        return None

def mostrar_status():
    df = carregar_csv()
    if df is None:
        return

    try:
        ultima = df.iloc[-1]

        timestamp = ultima["timestamp_iso"]
        device_id = ultima["device_id"]
        luz = float(ultima["luz_percent"])
        solo = float(ultima["solo_percent"])
        temperatura = float(ultima["temperatura_c"])
        umidade_ar = float(ultima["umidade_ar_percent"])

        previsao = obter_previsao_tempo()

        if previsao:
            chance_chuva = float(previsao["chance_chuva"] or 0)
            chuva_mm = float(previsao["chuva_mm"] or 0)
            temperatura_prevista = previsao["temperatura_prevista"]
            umidade_prevista = previsao["umidade_prevista"]
            hora_previsao = previsao["hora_previsao"]
        else:
            chance_chuva = 0
            chuva_mm = 0
            temperatura_prevista = "indisponivel"
            umidade_prevista = "indisponivel"
            hora_previsao = "indisponivel"

        status, mensagem = classificar_horta(
            solo, temperatura, luz, umidade_ar, chance_chuva, chuva_mm
        )

        print("\n==================================================")
        print("STATUS DA HORTA")
        print("==================================================")
        print(f"Horario da leitura: {timestamp}")
        print(f"Dispositivo: {device_id}")
        print(f"Luz: {luz:.1f}%")
        print(f"Solo: {solo:.1f}%")
        print(f"Temperatura atual: {temperatura:.1f} C")
        print(f"Umidade do ar atual: {umidade_ar:.1f}%")
        print("--------------------------------------------------")
        print("PREVISAO DO TEMPO")
        print(f"Hora da previsao: {hora_previsao}")
        print(f"Temperatura prevista: {temperatura_prevista}")
        print(f"Umidade prevista: {umidade_prevista}")
        print(f"Chance de chuva: {chance_chuva:.1f}%")
        print(f"Chuva prevista: {chuva_mm:.1f} mm")
        print("--------------------------------------------------")
        print(f"Classificacao: {status}")
        print(f"Mensagem: {mensagem}")
        print("==================================================\n")

    except Exception as e:
        print(f"Erro ao processar ultima linha do CSV: {e}")

if __name__ == "__main__":
    print("Monitor da horta iniciado...")
    print(f"Lendo arquivo: {CSV_FILE}")
    print(f"Atualizacao a cada {INTERVALO_SEGUNDOS} segundos")

    while True:
        mostrar_status()
        time.sleep(INTERVALO_SEGUNDOS)