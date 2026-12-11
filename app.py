from flask import Flask, request
import requests
import random

# ================= .SKENG CODE =================
SKENG_DICT = {
    "hi": "Niaje maze! Uko aje bro?",
    "hello": "Niaje wamlambez! Uko fiti?",
    "niaje": "Poa sana msee, uko aje wewe?",
    "poa": "Poa poa, niko tu hapa naskuma siku",
    "sasa": "Sasa msee wangu! Uko wapi?",
    "maze": "Maze niko hapa, sema tu",
    "nform": "Niko fiti kabisa, wewe nform?",
    "uko wapi": "Niko base tu, wewe uko wapi?",
    "uko aje": "Niko poa, naskuma tu life pole pole",
    "mboka": "Mboka ni noma maze, lakini tunajibamba",
    "fiti": "Eh, mambo iko fiti kabisa!",
    "sawa": "Sawa msee, tumekubaliana",
    "doh": "Doh ni noma, lakini tutapambana",
    "mzinga": "Wacha mzinga maze, maji ni life",
    "dem": "Dem anabamba sana bana",
    "msee": "Msee wangu wa nguvu!",
    "buda": "Buda boss, sema",
    "rada": "Niko rada kabisa, naskia kila kitu",
}

SKENG_JOKES = [
    "Msee alikua anacode na Python, akaambiwa 'uko na bug', akasema 'si bug ni feature!' 😂",
    "Mbona computer ilikua na stress? Juu ilikua na too many tabs open! 😂",
    "Msee wa math alikufa ju alikua anacount on his blessings, akachoka! 😂",
]

SKENG_MENU = """🤖 SKENG BOT MENU:
1. NIAJE - Nitakusalimia kiskeng
2. MENU - Hii menu hapa
3. JOKE - Joke ya mtaa
4. SKENG - Nikuchekeshe na skeng
"""

def skeng_reply(message, name="Msee"):
    message = message.lower().strip()
    if message in SKENG_DICT:
        return SKENG_DICT[message]
    if "niaje" in message:
        return f"Niaje {name}! Uko fiti ama nini?"
    if "uko wapi" in message:
        return "Niko base tu msee, wewe uko wapi?"
    if "uko aje" in message:
        return "Niko poa kabisa, life inasukuma tu"
    if "nform" in message:
        return "Niko fiti, wewe nform maze?"
    if "doh" in message or "pesa" in message:
        return "Doh ni noma msee, lakini tutapambana, tutatoboa!"
    return None

def reply_to_message(message, name="John"):
    skeng_answer = skeng_reply(message, name)
    if skeng_answer:
        return skeng_answer
    msg = message.lower().strip()
    if msg == "hi" or msg == "hello":
        return f"Hello {name}, welcome to my bot! 😊"
    elif msg == "menu":
        return SKENG_MENU
    elif msg == "joke":
        return random.choice(SKENG_JOKES)
    elif msg == "skeng":
        return "Niaje msee! Mimi ni bot wa mtaa. Niambie NIAJE, NFORM, ama UKO WAPI nikujibu kiskeng!"
    else:
        return "Sielewi maze. Type MENU ndio uone nini naweza kufanya."
# ================= END SKENG =================

app = Flask(__name__)

# --- PASTE YOUR TOKEN HERE ---
ACCESS_TOKEN = "EABFUZCZAsQCmsBTIzGPb7lzz5nl0W2hVQg9a4SqrIZCZCcc9ubWDjWZBGydSshHzTZAESgt3BIj2DRhzNIOfcpZCxcxBXp3ZCzeNDaVI0rxAUX47FFNjbFjzy4qHlBP9BbshF6necto5uJQyTnnb8ntD4FtpO3fj9aHKKfGbk21JKySg4gfZAGn9ZCcDkkYDl4q6ZC4PJBuShgamRPqqph5ZAqZAhaHRTERZC6CibMv9R7AeRrQc9AZCZAe6aX6F0EnN1QGEXKnU2rHpjVCSGT8Rt8DH1rHO7AZBxKAZDZD"
# --- YOUR PHONE NUMBER ID - ALREADY FILLED ---
PHONE_NUMBER_ID = "1435536156318624"
VERIFY_TOKEN = "mysecret123"

@app.route("/webhook", methods=["GET"])
def verify():
    if request.args.get("hub.verify_token") == VERIFY_TOKEN:
        return request.args.get("hub.challenge")
    return "Wrong token", 403

@app.route("/webhook", methods=["POST"])
def webhook():
    data = request.json
    try:
        message = data['entry'][0]['changes'][0]['value']['messages'][0]
        sender_number = message['from']
        text = message['text']['body']
        sender_name = data['entry'][0]['changes'][0]['value']['contacts'][0]['profile']['name']
        reply_text = reply_to_message(text, sender_name)
        url = f"https://graph.facebook.com/v22.0/{PHONE_NUMBER_ID}/messages"
        headers = {"Authorization": f"Bearer {ACCESS_TOKEN}", "Content-Type": "application/json"}
        payload = {"messaging_product": "whatsapp", "to": sender_number, "text": {"body": reply_text}}
        response = requests.post(url, headers=headers, json=payload)
        print("Facebook reply:", response.status_code, response.text)
    except Exception as e:
        print("Error:", e)
    return "OK", 200

if __name__ == "__main__":
    app.run(port=5000)
