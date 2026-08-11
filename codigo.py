import time

import pyautogui

pyautogui.press('win')
time.sleep(3)  # Wait for the Start menu to open

pyautogui.write('chrome') 
time.sleep(3)  # Wait for the search results to appear 

pyautogui.press('enter')# Press the Windows key

# Espera o Chrome abrir
time.sleep(3)

# Digita o site do LinkedIn
pyautogui.write("linkedin.com")
pyautogui.press("enter")

# Espera o site carregar
time.sleep(3)

# Pesquisa pelo Vini
pyautogui.write("Vinicius Belchior Santos")
pyautogui.press("enter")

# Espera aparecer os resultados
time.sleep(3)

# Pressiona TAB algumas vezes até chegar no primeiro resultado
for i in range(6):
    pyautogui.press("tab")
    time.sleep(0.5)

# Abre o perfil selecionado
pyautogui.press("enter")