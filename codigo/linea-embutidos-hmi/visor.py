"""Visor HMI de la moledora (Carnices).

Lee el PLC por Modbus TCP (OpenPLC Runtime) y muestra el estado en una ventana.

Mapa Modbus (OpenPLC):
    Motor          %QX0.0  -> coil 0
    Pasta_Caliente %QX0.1  -> coil 1
    Lote_Listo     %QX0.2  -> coil 2
    Kilos          %QW0    -> holding register 0
    Temperatura    %IW0    -> input register 0
"""

import tkinter as tk

from pymodbus.client import ModbusTcpClient

PLC_IP = "127.0.0.1"  # donde corre el OpenPLC Runtime
PLC_PUERTO = 502
INTERVALO_MS = 500  # cada cuánto se lee el PLC

cliente = ModbusTcpClient(PLC_IP, port=PLC_PUERTO)

ventana = tk.Tk()
ventana.title("Moledora - Carnices")


def crear_foco(texto):
    lbl = tk.Label(ventana, text=texto, width=20, font=("Arial", 14), bg="gray")
    lbl.pack(pady=4)
    return lbl


lbl_motor = crear_foco("Motor")
lbl_caliente = crear_foco("Pasta caliente")
lbl_lote = crear_foco("Lote listo")
lbl_kilos = tk.Label(ventana, text="Kilos: -", font=("Arial", 18))
lbl_kilos.pack(pady=8)
lbl_temp = tk.Label(ventana, text="Temp: -", font=("Arial", 18))
lbl_temp.pack(pady=8)
lbl_estado = tk.Label(ventana, text="Conectando...", font=("Arial", 10))
lbl_estado.pack(pady=4)


def pintar(lbl, encendido, color_on):
    lbl.config(bg=color_on if encendido else "gray")


def actualizar():
    try:
        if not cliente.connected:
            cliente.connect()
        coils = cliente.read_coils(0, count=3)
        kilos = cliente.read_holding_registers(0, count=1)
        temp = cliente.read_input_registers(0, count=1)

        if not coils.isError():
            pintar(lbl_motor, coils.bits[0], "green")
            pintar(lbl_caliente, coils.bits[1], "red")
            pintar(lbl_lote, coils.bits[2], "orange")
        if not kilos.isError():
            lbl_kilos.config(text=f"Kilos: {kilos.registers[0]}")
        if not temp.isError():
            lbl_temp.config(text=f"Temp: {temp.registers[0]} °C")
        lbl_estado.config(text=f"Conectado a {PLC_IP}")
    except Exception as error:  # sin conexión con el PLC
        lbl_estado.config(text=f"Sin conexión: {error}")

    ventana.after(INTERVALO_MS, actualizar)


actualizar()
ventana.mainloop()
cliente.close()
