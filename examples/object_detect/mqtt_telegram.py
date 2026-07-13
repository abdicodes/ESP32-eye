import paho.mqtt.client as mqtt
import requests

# ==========================================
# Configuration
# ==========================================
TELEGRAM_BOT_TOKEN = "8923500525:AAErIzatoK1ddeMOfCpyMb75XcmfFVAtmRs"
TELEGRAM_CHAT_ID = "888579346"

MQTT_BROKER = "172.20.10.6" # Your broker IP
MQTT_PORT = 1883
MQTT_TOPIC = "esp32/eye/pedestrian" # The topic from your ESP32 code

# ==========================================
# Functions
# ==========================================
def send_telegram_message(message_text):
    """Sends a message to your Telegram app via the Bot API."""
    url = f"https://api.telegram.org/bot{TELEGRAM_BOT_TOKEN}/sendMessage"
    payload = {
        "chat_id": TELEGRAM_CHAT_ID,
        "text": message_text
    }
    try:
        response = requests.post(url, json=payload)
        if response.status_code == 200:
            print("Telegram notification sent successfully!")
        else:
            print(f"Failed to send Telegram message: {response.text}")
    except Exception as e:
        print(f"Error connecting to Telegram: {e}")

def on_connect(client, userdata, flags, rc):
    if rc == 0:
        print(f"Connected to MQTT Broker at {MQTT_BROKER}")
        client.subscribe(MQTT_TOPIC)
        print(f"Listening for messages on: {MQTT_TOPIC}...")
    else:
        print(f"Failed to connect, return code {rc}")

def on_message(client, userdata, msg):
    # Decode the MQTT payload
    payload = msg.payload.decode('utf-8')
    print(f"[{msg.topic}] Triggered! Payload: {payload}")
    
    # Format the message and send to Telegram
    alert_message = f"🚨 *Camera Alert*\n{payload}"
    send_telegram_message(alert_message)

# ==========================================
# Main Execution
# ==========================================
if __name__ == "__main__":
    client = mqtt.Client()
    client.on_connect = on_connect
    client.on_message = on_message

    print("Starting MQTT to Telegram Bridge...")
    client.connect(MQTT_BROKER, MQTT_PORT, 60)
    
    # This keeps the script running forever, listening for messages
    client.loop_forever()