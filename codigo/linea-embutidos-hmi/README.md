# Línea de embutidos: HMI + PLC simulado

Simulación de la moledora de una línea de producción de embutidos. Un PLC simulado en OpenPLC corre la lógica en ladder, y un visor en Python lee su estado por Modbus TCP y lo muestra en pantalla.

Es un proyecto personal para practicar automatización industrial (PLC, Modbus, HMI).

## Stack

- OpenPLC Editor + OpenPLC Runtime v4 en Windows
- Programa en ladder (LD)
- Servidor Modbus TCP del Runtime en el puerto 502
- HMI en Python con tkinter + pymodbus

## Lógica del PLC

- **Arranque / paro:** el motor arranca con el pulsador de arranque y se queda enclavado hasta que se pulsa paro.
- **Conteo de kilos:** un contador CTU suma un pulso por cada kilo molido. Al llegar a 3 (PV = 3) activa `Lote_Listo` y bloquea el motor. Reset reinicia el contador.
- **Temperatura:** una comparación GT activa `Pasta_Caliente` cuando la temperatura de la pasta pasa del límite.

## Mapa Modbus

| Variable | Dirección OpenPLC | Modbus |
|---|---|---|
| Motor | %QX0.0 | coil 0 |
| Pasta_Caliente | %QX0.1 | coil 1 |
| Lote_Listo | %QX0.2 | coil 2 |
| Kilos | %QW0 | holding register 0 |
| Temperatura | %IW0 | input register 0 |

## Cómo correrlo

Con el OpenPLC Runtime corriendo el programa en la misma máquina:

```bash
pip install -r requirements.txt
python visor.py
```

El visor se conecta a `127.0.0.1:502` y refresca cada medio segundo.

## Notas

- No hay E/S física, así que las entradas (arranque, paro, pulso de kilo, reset) se fuerzan desde el debugger del OpenPLC Editor.
- La temperatura todavía no se alimenta; es el siguiente paso.
- El programa ladder vive en el proyecto de OpenPLC y todavía no está incluido en esta carpeta.
