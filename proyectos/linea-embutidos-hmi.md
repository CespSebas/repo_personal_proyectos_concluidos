# Línea de embutidos: HMI + PLC simulado

**Código:** público → [codigo/linea-embutidos-hmi/](../codigo/linea-embutidos-hmi/)
**Tipo:** automatización industrial (simulación) · **Estado:** en curso

## Resumen

Simulación de la moledora de una línea de embutidos: lógica en ladder sobre OpenPLC y un visor HMI en Python que lee el PLC por Modbus TCP.

## Funcionalidad

- Arranque y paro del motor con enclavamiento
- Conteo de kilos con contador CTU que marca el lote listo y detiene el motor
- Alarma de pasta caliente por comparación de temperatura
- Visor HMI con el estado del motor, alarmas, kilos y temperatura

## Stack

OpenPLC Editor · OpenPLC Runtime v4 · Ladder · Modbus TCP · Python · tkinter · pymodbus
