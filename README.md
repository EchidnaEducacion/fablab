# FabLab Echidna

Diseños de fabricación digital del proyecto [Echidna](https://echidna.es): piezas para **impresión 3D** y archivos para **corte láser**.

## Impresión 3D

| | Proyecto | Descripción |
| --- | --- | --- |
| <img src="impresion3d/carcasas/img/Base_EchidnaBlack.png" height="80"/> | [Carcasas](impresion3d/carcasas/) | Bases y tapas de protección para EchidnaBlack y EchidnaShield. |
| <img src="impresion3d/printbot/img/printbot_view2.jpg" height="80"/> | [PrintBot UNO](impresion3d/printbot/) | Printbot basado en Arduino UNO, diseñado para usarse con EchidnaShield. |
| <img src="impresion3d/printboat/img/printboat1.jpg" height="80"/> | [PrintBoat](impresion3d/printboat/) | Convierte el PrintBot UNO en un barco. |
| <img src="impresion3d/torreta/img/Torreta.png" height="80"/> | [Torreta láser](impresion3d/torreta/) | Complementos para montar un láser en la *pan tilt head* de eltitomanolo. |
| <img src="impresion3d/soportes-90/img/soportes_E.jpg" height="80"/> | [Soportes 90º](impresion3d/soportes-90/) | Soportes para mantener EchidnaShield en vertical. |
| <img src="impresion3d/llaveros-pins/img/Echidna_keyring.jpg" height="80"/> | [Llaveros y pins](impresion3d/llaveros-pins/) | Llaveros e imanes/pins con el logo de Echidna. |

## Corte láser

Todavía no hay diseños. Consulta [corte-laser/](corte-laser/).

## Estructura

```
impresion3d/<proyecto>/
corte-laser/<proyecto>/
    README.md   descripción, piezas, autoría y licencia
    stl/        piezas listas para imprimir (impresión 3D)
    corte/      archivos listos para cortar: svg, dxf (corte láser)
    fuentes/    archivos editables: FreeCAD, OpenSCAD, Inkscape...
    img/        imágenes y documentación
```

Para añadir un proyecto, copia [PLANTILLA_PROYECTO.md](PLANTILLA_PROYECTO.md) como `README.md` de la carpeta nueva. Incluye siempre los archivos fuente cuando existan, no solo el STL o el SVG final.

## Licencia

Salvo indicación contraria, los diseños se publican bajo [CC BY-SA 4.0](LICENSE). Algunos proyectos incluyen piezas de terceros con otra licencia, indicada en su README (por ejemplo, la [torreta](impresion3d/torreta/) contiene una pieza CC BY-NC-SA).

Los diseños vienen del repositorio [EchidnaEducacion/recursos](https://github.com/EchidnaEducacion/recursos), del que se ha conservado el historial de git.
