import keyboard

print("Presiona los botones de tu mezclador para ver cómo los detecta Python:")
def detectar_tecla(evento):
    print(f"Teclas presionada: {evento.name} | Código: {evento.scan_code}")

keyboard.on_press(detectar_tecla)
keyboard.wait()
