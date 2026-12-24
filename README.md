# Proyectos — Sebastián Céspedes

Desarrollador full-stack con formación en Lean Six Sigma. Este repositorio reúne mis proyectos: cada uno tiene una ficha breve con su resumen, funcionalidad y stack. Los que tienen código público enlazan a él; los privados solo tienen la ficha, sin código ni datos.

## Índice de proyectos

### Desarrollo web y software

| Proyecto | Descripción | Stack | Código | Ficha |
|---|---|---|---|---|
| Carnices | Sistema full-stack de gestión para un emprendimiento | Angular · Node.js · Prisma · MySQL | [público](https://github.com/CespSebas/carnices-showcase) | [ver](proyectos/carnices.md) |
| Panel de Facturas | Automatización de la facturación electrónica de Hacienda | Python · watchdog · IMAP/SMTP | [público](https://github.com/CespSebas/panel-facturas-carnices) | [ver](proyectos/panel-facturas-carnices.md) |
| Comercializadora Caces de Oro | Sitio web de catálogo para una empresa | HTML · CSS · JavaScript | [público](https://github.com/CespSebas/comercializadora-caces-de-oro-showcase) | [ver](proyectos/comercializadora-caces-de-oro.md) |
| App de Operaciones — Unicomer | Práctica profesional (en curso): migración de una app interna a arquitectura web | Angular · Java 21 · Spring Boot · PostgreSQL | privado | [ver](proyectos/app-operaciones-unicomer.md) |
| Motor de reglas de promociones | Proyecto personal: reglas de promociones y reportes de margen | C# · .NET · SQL Server | privado | [ver](proyectos/motor-promociones.md) |
| E-commerce con panel multi-rol | Proyecto universitario: portal con roles y despliegue en Docker | Angular · NestJS · Docker | privado | [ver](proyectos/ecommerce-multirol.md) |

### Automatización industrial

| Proyecto | Descripción | Stack | Código | Ficha |
|---|---|---|---|---|
| Línea de embutidos: HMI + PLC simulado | Moledora simulada en OpenPLC con un visor HMI que la lee por Modbus TCP | OpenPLC · Ladder · Modbus TCP · Python | [en este repo](codigo/linea-embutidos-hmi/) | [ver](proyectos/linea-embutidos-hmi.md) |

### Datos

| Proyecto | Descripción | Stack | Código | Ficha |
|---|---|---|---|---|
| Análisis de datos retail | Prueba técnica: estacionalidad, cohortes y experimento A/B | Python · DuckDB · SciPy | privado | [ver](proyectos/analisis-datos-retail.md) |

## Estructura del repositorio

```
proyectos/        una ficha por proyecto, todas con el mismo formato
codigo/           código de los proyectos que viven en este repositorio
  linea-embutidos-hmi/   visor HMI en Python para el PLC simulado
portafolio-web/   sitio web del portafolio (Vite + React + TypeScript)
netlify.toml      configuración de publicación del sitio
```

Los proyectos con código en su propio repositorio no se copian aquí: la ficha enlaza a ese repositorio. Las instrucciones para correr el sitio localmente están en [portafolio-web/README.md](portafolio-web/README.md).
