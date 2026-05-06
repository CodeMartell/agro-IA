import csv
from datetime import datetime, timezone
import paho.mqtt.client as mqtt

MQTT_HOST = "192.168.0.106"
MQTT_PORT = 1883
MQTT_TOPIC = "planta/+/+"
CSV_FILE = "agrosense_dataset.csv"

dados_atuais = {}

cabecalho = [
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

def criar_csv_se_nao_existir():
    try:
        with open(CSV_FILE, "x", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(cabecalho)
    except FileExistsError:
        pass

def regra_irrigacao(solo, temperatura, luz):
    if solo is None:
        return 0
    if solo < 30:
        return 1
    if solo < 40 and temperatura is not None and temperatura >= 30:
        return 1
    if solo < 35 and luz is not None and luz > 80:
        return 1
    return 0

def regra_anomalia(temperatura, umidade_ar, solo):
    if temperatura is not None and (temperatura < 10 or temperatura > 45):
        return 1
    if umidade_ar is not None and (umidade_ar < 15 or umidade_ar > 95):
        return 1
    if solo is not None and (solo < 0 or solo > 100):
        return 1
    return 0

def salvar_linha(device_id):
    estado = dados_atuais.get(device_id, {})

    if not all(k in estado for k in ["luz", "solo", "temperatura", "umidade_ar"]):
        return

    agora = datetime.now(timezone.utc)

    luz = float(estado["luz"])
    solo = float(estado["solo"])
    temperatura = float(estado["temperatura"])
    umidade_ar = float(estado["umidade_ar"])

    needs_irrigation_label = regra_irrigacao(solo, temperatura, luz)
    alerta_anomalia = regra_anomalia(temperatura, umidade_ar, solo)

    linha = [
        agora.isoformat(),
        int(agora.timestamp()),
        device_id,
        luz,
        solo,
        temperatura,
        umidade_ar,
        0,
        needs_irrigation_label,
        alerta_anomalia,
        "mqtt_esp32"
    ]

    with open(CSV_FILE, "a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(linha)

    print("Linha salva:", linha)

def on_connect(client, userdata, flags, rc):
    print("Conectado ao broker MQTT com código:", rc)
    client.subscribe(MQTT_TOPIC)
    print("Inscrito em:", MQTT_TOPIC)

def on_message(client, userdata, msg):
    topic = msg.topic
    payload = msg.payload.decode().strip()

    print(f"Recebido -> {topic}: {payload}")

    partes = topic.split("/")
    if len(partes) != 3:
        return

    raiz, device_id, metrica = partes

    if raiz != "planta":
        return

    if device_id not in dados_atuais:
        dados_atuais[device_id] = {}

    dados_atuais[device_id][metrica] = payload

    if all(k in dados_atuais[device_id] for k in ["luz", "solo", "temperatura", "umidade_ar"]):
        salvar_linha(device_id)
        dados_atuais[device_id] = {}

criar_csv_se_nao_existir()

client = mqtt.Client()
client.on_connect = on_connect
client.on_message = on_message

client.connect(MQTT_HOST, MQTT_PORT, 60)
client.loop_forever()