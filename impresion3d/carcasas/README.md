# Carcasas

Bases y tapas de protección para EchidnaBlack y EchidnaShield.

## Piezas

| Pieza | Vista | Archivo | Fuente |
| --- | --- | --- | --- |
| Base EchidnaBlack (taladros compatibles con Arduino UNO) | <img src="img/Base_EchidnaBlack.png" height="100"/> | [Base_EchidnaBlack.stl](stl/Base_EchidnaBlack.stl) | [FCStd](fuentes/Base_EchidnaBlack.FCStd) |
| Base EchidnaBlack alta | <img src="img/Base_EchidnaBlack_alta.png" height="100"/> | [Base_EchidnaBlack_alta.stl](stl/Base_EchidnaBlack_alta.stl) | [FCStd](fuentes/Base_EchidnaBlack_alta.FCStd) |
| Base EchidnaBlack con extensión base LEGO Technic (sin soportes) | <img src="img/Base_EchidnaBlack_LEGO.png" height="100"/> | [Base_EchidnaBlack_LEGO.stl](stl/Base_EchidnaBlack_LEGO.stl) | [FCStd](fuentes/Base_EchidnaBlack_LEGO.FCStd), [script](fuentes/construir_carcasa_lego.py), [logo](fuentes/logo_echidna.json) |
| Base EchidnaBlack con ladrillos LEGO Technic en los laterales (versión 0, de Jorge Lobo) | <img src="img/Base_EchidnaBlack_Bricks.png" height="100"/> | [Base_EchidnaBlack_Bricks.stl](stl/Base_EchidnaBlack_Bricks.stl) | — |
| Caja EchidnaShield | <img src="img/carcasa.png" height="100"/> | [Caixa_echidnaShield_001.stl](stl/Caixa_echidnaShield_001.stl) | [FCStd](fuentes/Caixa_echidnaShield_001.FCStd) |
| Tapa EchidnaShield con logo (requiere la caja) | <img src="img/Echidnalogo.png" height="100"/> | [Tapa_logo.stl](stl/Tapa_logo.stl) | [FCStd](fuentes/tapa_caja2_2.FCStd), [logo SVG](fuentes/echidna2.svg), [logo STL](fuentes/logo.stl) |
| Tapa EchidnaShield con nombre (requiere la caja) | <img src="img/tapanombre.png" height="100"/> | [tapa_nombre.stl](stl/tapa_nombre.stl) | [FCStd](fuentes/tapa_caja2_2.FCStd) |

## Base con extensión base LEGO Technic

Deriva de la base EchidnaBlack: la bandeja es la original y debajo lleva un zócalo con agujeros a paso de 8 mm (Ø5 mm, rebaje Ø6,2 × 0,4 mm). Mide 120 × 86 × 17 mm. El modelo es paramétrico: las cotas están en el objeto `Parametros` del FCStd y [construir_carcasa_lego.py](fuentes/construir_carcasa_lego.py) lo regenera a partir de `Base_EchidnaBlack.FCStd` (FreeCAD 26.3).

<img src="img/Base_EchidnaBlack_LEGO_foto1.jpg" height="220"/> <img src="img/Base_EchidnaBlack_LEGO_foto2.jpg" height="220"/> <img src="img/Base_EchidnaBlack_LEGO_inferior.jpg" height="220"/>

Autor: Javier Álvarez (@fjavierAJ), a partir de la base EchidnaBlack.

## Modelo de referencia

[EchidnaBlack_3D.stl](stl/EchidnaBlack_3D.stl) es un modelo 3D de la placa EchidnaBlack que sirve para diseñar y comprobar ajustes. No se imprime.

## Licencia

[CC BY-SA 4.0](../../LICENSE)
