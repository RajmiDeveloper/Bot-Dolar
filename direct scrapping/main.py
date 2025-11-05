import telebot
import requests
from dolar import *
from register import *
import time
import threading
import os
from datetime import datetime
from dotenv import load_dotenv
load_dotenv()
token = os.getenv("TOKEN")
oficial_txt = "Link a Dólar MEP"
mep_txt = "Link a Dólar Oficial"
bot = telebot.TeleBot(token)
own_rute = os.path.dirname(os.path.abspath(__file__))
known_chat_ids = set()
def get_dolar_report_text():
    """
    Obtiene los precios y devuelve el texto del reporte.
    """
    try:
        mep_data = get_dolar(mep_txt)
        oficial_data = get_dolar(oficial_txt)
        differences = difference(mep_data, oficial_data)
        
        txt = "--- Reporte Automático ---\n"
        txt += "Vender mep y comprar ofical: $" + str(differences["mepof"]) + "\n"
        txt += "Vender oficial y comprar mep: $" + str(differences["ofmep"]) + "\n"
        return txt
    except Exception as e:
        print(f"Error al generar el reporte: {e}")
        return None

def broadcast_report(txt = ""):
    print(f"Iniciando broadcast a {len(known_chat_ids)} chats...")
    txt_reporte = get_dolar_report_text()
    
    if txt_reporte is None and txt == "":
        print("No se pudo generar el reporte, cancelando broadcast.")
        return
    
    for chat_id in list(known_chat_ids):
        try:
            if txt == "":
                bot.send_message(chat_id, txt_reporte)
            else:
                bot.send_message(chat_id, txt)
            
        except Exception as e:
            print(f"Error al enviar a {chat_id}: {e}")
            if "chat not found" in str(e) or "bot was kicked" in str(e):
                known_chat_ids.remove(chat_id)
                print(f"Chat {chat_id} eliminado de la lista.")

@bot.message_handler(commands=['hola', 'start'])
def cmd_hola(message):
    chat_id = message.chat.id
    ids = every_line("chats.csv")
    if {"id": str(chat_id)} in ids:
        bot.send_message(chat_id, "Este chat ya esta en la lista")
    else:
        write_line(chat_id,"chats.csv")
        bot.send_message(chat_id, "¡Hola! He guardado este chat para futuras alertas.")
    
        get_chats()
    

@bot.message_handler(commands=['dolar'])
def cmd_dolar(message):
    chat_id = message.chat.id
    known_chat_ids.add(chat_id)
    
    bot.reply_to(message, "Procesando cotizaciones del dólar...")
    txt_reporte = get_dolar_report_text()
    if txt_reporte:
        bot.send_message(chat_id, txt_reporte)
    else:
        bot.send_message(chat_id, "Error al buscar precios.")
def start_bot():
    print("Iniciando el bot... (Presiona Ctrl+C para detener)")
    bot.polling(none_stop=True)

def get_chats():
    known_chat_ids = set()
    lines = every_line(os.path.join(own_rute, "chats.csv"))
    for l in lines:
        known_chat_ids.add(l['id'])

get_chats()
print("Iniciando el bot...")
threading.Thread(target=start_bot, daemon=True).start()
while True:
    try:
        mep_data = get_dolar(mep_txt)
        oficial_data = get_dolar(oficial_txt)
        differences = difference(mep_data, oficial_data)
        new_line = [datetime.now(), differences["mepof"], differences["ofmep"]]
        if new_line[1] != last_line()[1] and new_line[2] != last_line()[2]:
            write_line(new_line, 'log.csv')
            if(float(differences["mepof"] )> 0 or float(differences["ofmep"] ) > 0):
                print("dif > 0")
                broadcast_report()
            else:
                print("dif < 0")
            
            print(f"Broadcast completo. Durmiendo 60 segundos...")
        else:
            print("sin variacion")
        time.sleep(60) 
        
    except KeyboardInterrupt:
        print("\nDeteniendo bucle principal...")
        break
    except Exception as e:
        print(f"Error en el bucle principal: {e}")
        time.sleep(60)