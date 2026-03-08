import tkinter as tk
from tkinter import scrolledtext
import requests

urls = [
    "https://github.com/",
    "https://www.binance.com/en",
    "https://tomtit.tomsk.ru/",
    "https://jsonplaceholder.typicode.com/",
    "https://moodle.tomtit-tomsk.ru/"
]

def get_status(code):
    if code == 200:
        return "доступен"
    elif code == 403:
        return "вход запрещен"
    elif code == 404:
        return "не найден"
    elif code >= 500:
        return "не доступен"
    else:
        return "не доступен"

def check_urls():
    output_text.delete(1.0, tk.END) 
    for url in urls:
        try:
            response = requests.get(url, timeout=5)
            code = response.status_code
            status = get_status(code)
            output_text.insert(tk.END, f"{url} – {status} – {code}\n")
        except requests.exceptions.RequestException:
            output_text.insert(tk.END, f"{url} – не доступен – нет ответа\n")

root = tk.Tk()
root.title("Проверка доступности URL")

check_button = tk.Button(root, text="Проверить URL", command=check_urls)
check_button.pack(pady=10)

output_text = scrolledtext.ScrolledText(root, width=80, height=15)
output_text.pack(padx=10, pady=10)

root.mainloop()
