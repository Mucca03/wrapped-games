# Wrapped Games

[English](README.md) · **Español**

¿Cuánto de tu año jugaste fuera de Steam? Wrapped Games reúne **Steam, Heroic, Lutris, Heronite y, opcionalmente, tus partidas de VALORANT** en un único informe HTML para Linux que funciona sin conexión.

![Resumen de 2026 con The Witcher 3, Celeste y Dungeons & Degenerate Gamblers en el podio](docs/cover.jpg)

La portada original muestra mi historial de 2026 antes de agregar VALORANT. De las **465 h 15 min estimadas**, **139 h 25 min** fueron fuera de Steam. Excluí cinco sesiones de pruebas de ese ejemplo. La versión pública lee tus propios registros sin aplicar mis exclusiones personales.

## Primeros pasos

Necesitas Linux, Python 3.11 o posterior con `venv` y tiempo registrado en un lanzador compatible o un CSV de VALORANT. La interfaz está en inglés.

```bash
git clone https://github.com/Mucca03/wrapped-games.git
cd wrapped-games
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python wrapped-games --open
```

El comando crea **`Wrapped - Games.html`** en tu escritorio. Mantén `wrapped-games` y `wrapped.html` juntos en el repositorio. El informe generado es un solo archivo y puedes moverlo donde quieras. Vuelve a ejecutar el comando para actualizarlo.

| Opción | Función |
| --- | --- |
| `--open` | Abre el informe en tu navegador predeterminado. |
| `--dest DIR` | Elige una carpeta de destino. Por defecto usa el escritorio de XDG o, en su defecto, `~/Desktop`. |
| `--import-replay HTML` | Importa una página de Steam Replay guardada en tu equipo. Es opcional. |
| `--valorant CSV` | Añade las partidas de un CSV local en esta ejecución. |
| `--valorant-cover IMAGEN` | Usa una portada local para VALORANT. |
| `--hub` | Añade un enlace de regreso a `index.html`. Combínalo con `--dest ~/Wrapped` para usar [Wrapped Hub](https://github.com/Mucca03/wrapped-hub). |

## Recorrido

![Recorrido por las portadas, las bibliotecas, el calendario, los logros, las plataformas y la descarga en PNG](docs/tour.gif)

- Alterna entre un **año** y el **histórico** (*All time*). Busca un juego en el ranking o explora las portadas por lanzador.
- Selecciona un **mes** para ver a qué jugaste. Abre un **día** de color para ver sesiones, instalaciones y logros en hora local.
- En **Habits** encontrarás tus horarios, días favoritos, rachas y la sesión más larga registrada.
- En **Story mode**, usa las flechas o desliza el dedo para cambiar de capítulo. **Share card** exporta un PNG de 1080 × 1920 del resumen o de una biblioteca.
- **Stories** reúne títulos que empiezan igual y destaca partidas y sistemas operativos cuando hay datos. Las agrupaciones por saga son aproximadas.

![Tarjetas de Linux, VALORANT y la saga Mafia](docs/game-cards.jpg)

## Capturas

| Biblioteca de Lutris | Ficha de un juego de Heroic |
| --- | --- |
| ![Ocho juegos de Lutris, entre ellos Watch Dogs y Pragmata](docs/lutris.jpg) | ![Tiempo y fechas de Mafia III en Heroic y GOG](docs/game.jpg) |
| **Tiempo mensual por lanzador** | **Un día en el calendario** |
| ![Agosto en el desglose mensual](docs/monthly.jpg) | ![Celeste y Mafia el 4 de agosto](docs/day.jpg) |
| **Hábitos de juego** | **Diario de logros** |
| ![Horas de inicio y días de la semana](docs/habits.jpg) | ![Colecciones completas de Steam y logros con fecha](docs/achievements.jpg) |
| **Desglose por plataforma** | **Vista previa de la tarjeta** |
| ![Reparto entre Steam, Heroic y Lutris](docs/platforms.jpg) | ![Selección de tarjeta antes de descargar el PNG](docs/share.jpg) |

<details>
<summary>Vista móvil y tarjetas exportadas</summary>

<p>
  <img src="docs/mobile.jpg" width="27%" alt="Resumen en un teléfono">
  <img src="docs/card-overview.jpg" width="33%" alt="Tarjeta del año">
  <img src="docs/card-lutris.jpg" width="33%" alt="Tarjeta de Lutris">
</p>
</details>

## ¿Cómo se calcula el tiempo?

| Fuente | Ubicación predeterminada | Datos utilizados |
| --- | --- | --- |
| Steam | `~/.local/share/Steam` | Contadores históricos, sesiones cerradas en el registro de procesos, fechas de logros y portadas locales. |
| Heroic | `~/.config/heroic` | Bibliotecas de Epic y GOG, contadores, fechas de juego y logros disponibles de GOG. |
| Lutris | `~/.local/share/lutris/pga.db` | Juegos ajenos a Steam, horas, instalación y última partida. SQLite se abre en modo de solo lectura. |
| Heronite | `~/.local/share/heronite` | Sesiones adicionales, tiempo en Epic y GOG y logros. Las entradas duplicadas de Lutris se mantienen en Lutris. |

El generador respeta `XDG_DATA_HOME` y `XDG_CONFIG_HOME`. Las rutas predeterminadas corresponden a instalaciones nativas de Linux. Las rutas de Flatpak y las carpetas personalizadas no se detectan automáticamente. Si falta una portada se muestran las iniciales.

**Las cifras anuales y mensuales son estimaciones.** Un contador histórico por sí solo no indica cuándo jugaste. El tiempo de Heroic y Lutris se asigna a un período cuando las fechas de inicio y final caben en él. El primer logro puede ayudar a estimar un inicio ausente en Heroic. Las reinstalaciones, los juegos abiertos en pausa y los registros incompletos pueden alterar los resultados. Las horas sin mes confirmado explican por qué las barras mensuales pueden sumar menos que el total anual.

Si Heroic y Heronite comparten un identificador, se conserva el mayor contador histórico. El ranking agrupa los títulos que coinciden entre bibliotecas. **Sources** detalla las estimaciones y permite asignar temporalmente a un año ciertos juegos sin fecha.

### Opcional: completar el historial de Steam

Guarda tu página de Steam Replay como **archivo HTML** que conserve sus datos incrustados. Usa la misma cuenta que en tu perfil local de Steam:

```bash
.venv/bin/python wrapped-games --import-replay ~/Descargas/replay.html --open
```

El importador se probó con **Steam Replay 2026**. Comprueba la cuenta y los totales mensuales y guarda el identificador de cuenta y las estadísticas en `~/.local/share/wrapped-games/replay-2026.json`. Las siguientes ejecuciones reutilizan ese archivo. Elimínalo para volver a usar solo los datos locales de Steam.

Para los juegos incluidos en el Replay de 2026, las sesiones locales hasta el 14 de diciembre UTC siguen aportando fechas al calendario sin duplicar el tiempo. Las sesiones posteriores y los demás juegos pueden sumar horas. Si hay varios perfiles de Steam, se elige el último modificado y se omiten los registros de procesos compartidos. Steam puede cambiar el formato de su página; el informe también funciona sin Replay.

**Platforms** muestra el tiempo estimado en Linux y Windows para juegos con porcentajes por sistema en Replay. Si creaste la caché con una versión anterior, importa de nuevo la página guardada. El tiempo sin sistema identificado queda fuera del desglose.

### Opcional: partidas de VALORANT

![Partidas, rango máximo, agente favorito, bajas y racha de victorias](docs/valorant.jpg)

Prepara un CSV en UTF-8 con una fila por partida. La importación es local. No requiere iniciar sesión en Riot ni sincroniza la cuenta.

```csv
date,seconds,agent,map,rank,result,kills,deaths,assists
2025-04-18T20:15:00,1930,Sage,Ascent,Gold 2,victory,18,12,7
2025-04-19T21:00:00,1575,Sova,Haven,,defeat,10,15,4
```

Usa fechas y horas de inicio únicas en formato ISO, segundos enteros (1 a 86400), puntuaciones no negativas y `victory`, `defeat` o `tied`. El rango es opcional; escríbelo en inglés para calcular el máximo. Se ignoran las columnas adicionales. Evita los nombres de cuenta en los campos visibles. Incluye el CSV cada vez que generes el informe:

```bash
.venv/bin/python wrapped-games --valorant ~/Descargas/partidas.csv --dest ~/Wrapped --hub
```

## Privacidad y desarrollo

Tras instalar las dependencias, puedes generar y consultar el informe sin conexión. El HTML contiene historial, fechas y portadas. Se guarda con permisos `0600` y el generador evita sobrescribir archivos HTML ajenos. **Comparte un PNG si solo quieres mostrar lo más destacado.**

El generador de Python está en [`wrapped-games`](wrapped-games). [`wrapped.html`](wrapped.html) contiene el CSS y la lógica del navegador. Ejecuta las pruebas con `.venv/bin/python -m unittest discover -s tests`.

Código bajo licencia [MIT](LICENSE). Consulta los [créditos](THIRD-PARTY.md) y el proyecto de música [Wrapped Fusión](https://github.com/Mucca03/wrapped-fusion).
