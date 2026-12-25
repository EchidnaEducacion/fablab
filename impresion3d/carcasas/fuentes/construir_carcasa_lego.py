# -*- coding: utf-8 -*-
"""
Carcasa EchidnaBlack con base LEGO - construcción paramétrica en FreeCAD
========================================================================

Qué hace
--------
Abre la base original de EchidnaBlack (Base_EchidnaBlack.FCStd), la deja intacta
dentro del grupo «Bandeja_original» y le añade debajo un zócalo compatible con
LEGO Technic: rejilla de agujeros verticales y agujeros horizontales en los dos
laterales y en la trasera. Todas las cotas nuevas están en el conjunto de
variables «Parametros» y las operaciones se enlazan a él con expresiones, así
que el modelo se edita cambiando esos valores en el panel de propiedades.

Cómo se usa
-----------
  - Sin interfaz:  freecadcmd construir_carcasa_lego.py
  - Con interfaz:  Macro > Macros... > ejecutar este archivo
                   (o en la consola de Python:  exec(open(RUTA).read()) )

Las tres rutas de abajo se pueden cambiar con variables de entorno
(ECHIDNA_ORIGINAL, ECHIDNA_LOGO, ECHIDNA_SALIDA) o editándolas aquí.

Sistema de coordenadas: el del archivo original. La cara de apoyo de la placa
está en z = -2, el fondo de la bandeja en z = -7 y la base del zócalo en
z = z_base (-12). La pieza final «Carcasa_LEGO» se sube para que apoye en z = 0.
"""
import os, json
import FreeCAD as App
import Part

def _carpeta():
    """Carpeta del proyecto: la del script si se conoce; si no, la primera que contenga el original."""
    candidatas = []
    if "__file__" in globals():
        candidatas.append(os.path.dirname(os.path.abspath(__file__)))
    candidatas += [os.getcwd(), os.path.expanduser("~/Documents/fablab/impresion3d/carcasas/fuentes")]
    for c in candidatas:
        if os.path.exists(os.path.join(c, "Base_EchidnaBlack.FCStd")):
            return c
    return candidatas[0]


AQUI = _carpeta()
ORIGINAL = os.environ.get("ECHIDNA_ORIGINAL", os.path.join(AQUI, "Base_EchidnaBlack.FCStd"))
LOGO = os.environ.get("ECHIDNA_LOGO", os.path.join(AQUI, "logo_echidna.json"))
SALIDA = os.environ.get("ECHIDNA_SALIDA", os.path.join(AQUI, "Base_EchidnaBlack_LEGO.FCStd"))

V = App.Vector
SOBRA = "1 mm"          # lo que sobresalen las herramientas de corte para no dejar caras coincidentes

# ----------------------------------------------------------------------------
# 1. Parámetros
# ----------------------------------------------------------------------------
# Se guardan en un conjunto de variables (App::VarSet) llamado «Parametros».
# (grupo, nombre, tipo, valor o "=fórmula", descripción)
L, D, N = "App::PropertyLength", "App::PropertyDistance", "App::PropertyInteger"
G1, G2, G3, G4 = "1 Bandeja original", "2 Zocalo", "3 Agujeros LEGO", "4 Logotipo"
PARAMETROS = [
    # Leído del diseño original: se actualiza solo si cambia la bandeja
    (G1, "x_min", D, "=Box023.Placement.Base.x", "Borde izquierdo de la carcasa"),
    (G1, "y_min", D, "=Box023.Placement.Base.y", "Borde frontal de la carcasa"),
    (G1, "largo", L, "=Box023.Length", "Largo exterior (X)"),
    (G1, "ancho", L, "=Box023.Width", "Ancho exterior (Y)"),
    (G1, "radio_esquina", L, "16 mm", "Radio de las esquinas exteriores (el mismo que Fillet030)"),
    (G1, "z_fondo_bandeja", D, "=Box023.Placement.Base.z + Fillet031.Placement.Base.z", "Cara inferior de la bandeja original"),
    (G1, "z_suelo", D, "=z_fondo_bandeja - Thickness.Value", "Cara superior del suelo de la bandeja (bajo los pines de la placa)"),
    (G1, "z_apoyo_placa", D, "=Box027.Placement.Base.z", "Cara donde apoya la placa EchidnaBlack"),
    (G1, "hueco_y", D, "=Box025.Placement.Base.y", "Borde frontal del hueco interior de la bandeja"),
    (G1, "frente_x", D, "=Box013.Placement.Base.x", "Zona de conectores frontales: inicio en X"),
    (G1, "frente_largo", L, "=Box013.Length", "Zona de conectores frontales: largo"),
    (G2, "z_base", D, "-12 mm", "Cara de apoyo en la cama (base del zocalo)"),
    (G2, "z_faldon", D, "-4.2 mm", "Altura a la que llega el faldon en laterales y trasera"),
    (G2, "ancho_faldon", L, "9 mm", "Ancho del faldon desde la pared exterior (cubre los agujeros horizontales)"),
    (G2, "radio_hueco", L, "4 mm", "Radio de esquina del vaciado interior del zocalo"),
    (G3, "paso_lego", L, "8 mm", "Distancia entre agujeros (modulo LEGO)"),
    (G3, "n_columnas", N, 12, "Agujeros a lo largo (X)"),
    (G3, "n_filas", N, 8, "Agujeros a lo ancho (Y)"),
    (G3, "x_primera", D, "=x_min + largo / 2 - (n_columnas - 1) * paso_lego / 2", "X de la primera columna (rejilla centrada en la carcasa)"),
    (G3, "y_primera", D, "14 mm", "Y de la primera fila (deja sitio al rebaje junto a las esquinas del hueco)"),
    (G3, "d_agujero", L, "5 mm", "Diametro de los agujeros de la rejilla (verticales)"),
    (G3, "d_agujero_h", L, "5 mm", "Diametro de los agujeros horizontales (laterales y trasera)"),
    (G3, "d_avellanado", L, "6.2 mm", "Diametro del rebaje para el collar del pin"),
    (G3, "prof_avellanado", L, "0.4 mm", "Profundidad del rebaje"),
    (G3, "altura_eje_h", L, "3.9 mm", "Altura del eje de los agujeros horizontales sobre la base"),
    (G3, "long_agujero_h", L, "6.45 mm", "Tramo recto de los agujeros horizontales"),
    (G3, "d_alivio", L, "6.2 mm", "Diametro del alivio del fondo (donde abre el clip del pin)"),
    (G3, "long_alivio", L, "1.4 mm", "Longitud del alivio del fondo"),
    (G4, "prof_logo", L, "1.25 mm", "Profundidad del grabado del logotipo"),
]


def crear_parametros(doc):
    vs = doc.addObject("App::VarSet", "Parametros")
    vs.Label = "Parametros"
    for grupo, nombre, tipo, valor, desc in PARAMETROS:
        vs.addProperty(tipo, nombre, grupo, desc)
        if isinstance(valor, str) and valor.startswith("="):
            vs.setExpression(nombre, valor[1:])
        else:
            setattr(vs, nombre, valor)
    doc.recompute([vs])
    return vs


# ----------------------------------------------------------------------------
# 2. Utilidades
# ----------------------------------------------------------------------------
def P(nombre):
    return "Parametros." + nombre


def expr(obj, **props):
    """Enlaza propiedades a expresiones.  expr(caja, Length='Parametros.largo')"""
    for prop, e in props.items():
        obj.setExpression(prop.replace("__", "."), e)


def prisma_redondeado(doc, nombre, x, y, largo, ancho, radio, z0, z1):
    """Prisma de planta rectangular con esquinas redondeadas, entre z0 y z1.
    Se construye como un rectángulo encogido el radio + equidistancia 2D + extrusión,
    de modo que todas las cotas quedan enlazadas a «Parametros»."""
    plano = doc.addObject("Part::Plane", nombre + "_planta")
    expr(plano, Length="%s - 2 * %s" % (largo, radio), Width="%s - 2 * %s" % (ancho, radio),
         Placement__Base__x="%s + %s" % (x, radio), Placement__Base__y="%s + %s" % (y, radio),
         Placement__Base__z=z0)
    eq = doc.addObject("Part::Offset2D", nombre + "_contorno")
    eq.Source = plano; eq.Mode = "Skin"; eq.Join = "Arc"; eq.Fill = False
    expr(eq, Value=radio)
    ex = doc.addObject("Part::Extrusion", nombre)
    ex.Base = eq; ex.DirMode = "Custom"; ex.Dir = V(0, 0, 1); ex.Solid = True; ex.Symmetric = False
    expr(ex, LengthFwd="%s - (%s)" % (z1, z0))
    return ex


def cilindro(doc, nombre, radio, alto, x, y, z, eje="z"):
    """Cilindro con base en (x, y, z) y eje +z, +x o -y."""
    c = doc.addObject("Part::Cylinder", nombre)
    rot = {"z": App.Rotation(), "x": App.Rotation(V(0, 1, 0), 90), "-y": App.Rotation(V(1, 0, 0), 90)}[eje]
    c.Placement = App.Placement(V(0, 0, 0), rot)
    expr(c, Radius=radio, Height=alto, Placement__Base__x=x, Placement__Base__y=y, Placement__Base__z=z)
    return c


def fusion(doc, nombre, objetos):
    f = doc.addObject("Part::MultiFuse", nombre); f.Shapes = objetos; return f


def corte(doc, nombre, base, herramienta):
    c = doc.addObject("Part::Cut", nombre); c.Base = base; c.Tool = herramienta; return c


def matriz(doc, nombre, base, nx, ny, paso):
    """Matriz ortogonal de Draft enlazada a «Parametros» (nx, ny y paso son expresiones)."""
    import Draft
    m = Draft.make_ortho_array(base, v_x=V(8, 0, 0), v_y=V(0, 8, 0), v_z=V(0, 0, 8), n_x=1, n_y=1, n_z=1, use_link=False)
    m.Label = nombre
    m.Fuse = False
    expr(m, NumberX=nx, NumberY=ny, IntervalX__x=paso, IntervalY__y=paso)
    return m


# ----------------------------------------------------------------------------
# 3. Construcción
# ----------------------------------------------------------------------------
def construir():
    for abierto in list(App.listDocuments().values()):       # si el resultado ya está abierto, se cierra antes de regenerarlo
        if abierto.FileName and os.path.abspath(abierto.FileName) == os.path.abspath(SALIDA):
            App.closeDocument(abierto.Name)
    doc = App.openDocument(ORIGINAL)
    doc.saveAs(SALIDA)
    originales = list(doc.Objects)

    crear_parametros(doc)

    # --- 3.1 Zócalo: prisma con la planta de la carcasa, vaciado donde va la placa ---------------
    prisma = prisma_redondeado(doc, "Zocalo_prisma", P("x_min"), P("y_min"), P("largo"), P("ancho"),
                               P("radio_esquina"), P("z_base"), P("z_faldon"))
    # hueco de la placa: nada del zócalo por encima del suelo original de la bandeja
    hueco = prisma_redondeado(doc, "Hueco_placa",
                              "%s + %s" % (P("x_min"), P("ancho_faldon")), P("hueco_y"),
                              "%s - 2 * %s" % (P("largo"), P("ancho_faldon")),
                              "%s + %s - %s - %s" % (P("y_min"), P("ancho"), P("ancho_faldon"), P("hueco_y")),
                              P("radio_hueco"), P("z_suelo"), "%s + %s" % (P("z_faldon"), SOBRA))
    # frente: el zócalo solo llega al fondo de la bandeja, para dejar libre la zona de conectores
    rebaje = doc.addObject("Part::Box", "Rebaje_frontal")
    expr(rebaje, Length=P("frente_largo"), Width="%s - %s + %s" % (P("hueco_y"), P("y_min"), SOBRA),
         Height="%s - %s + %s" % (P("z_faldon"), P("z_fondo_bandeja"), SOBRA),
         Placement__Base__x=P("frente_x"), Placement__Base__y="%s - %s" % (P("y_min"), SOBRA),
         Placement__Base__z=P("z_fondo_bandeja"))
    zocalo_v = corte(doc, "Zocalo_vaciado", prisma, hueco)
    zocalo = corte(doc, "Zocalo", zocalo_v, rebaje)

    # --- 3.2 Unión con la bandeja original --------------------------------------------------------
    cuerpo = fusion(doc, "Cuerpo", [doc.getObject("Fusion011"), zocalo])

    # --- 3.3 Agujero vertical tipo y rejilla ------------------------------------------------------
    r_ag, r_av = P("d_agujero") + " / 2", P("d_avellanado") + " / 2"
    zb = "%s - %s" % (P("z_base"), SOBRA)
    av_paso = cilindro(doc, "AgujeroV_paso", r_ag, "%s - %s + 2 * %s" % (P("z_suelo"), P("z_base"), SOBRA),
                       P("x_primera"), P("y_primera"), zb)
    av_rebaje = cilindro(doc, "AgujeroV_avellanado", r_av, "%s + %s" % (P("prof_avellanado"), SOBRA),
                         P("x_primera"), P("y_primera"), zb)
    # transición cónica a 45° entre el rebaje y el agujero: evita el escalón en voladizo al imprimir
    av_cono = doc.addObject("Part::Cone", "AgujeroV_transicion")
    expr(av_cono, Radius1=r_av, Radius2=r_ag, Height="(%s - %s) / 2" % (P("d_avellanado"), P("d_agujero")),
         Placement__Base__x=P("x_primera"), Placement__Base__y=P("y_primera"),
         Placement__Base__z="%s + %s" % (P("z_base"), P("prof_avellanado")))
    # rebaje también por la cara superior (dentro de la bandeja), como en las vigas Technic
    av_rebaje_sup = cilindro(doc, "AgujeroV_avellanado_sup", r_av, "%s + %s" % (P("prof_avellanado"), SOBRA),
                             P("x_primera"), P("y_primera"), "%s - %s" % (P("z_suelo"), P("prof_avellanado")))
    agujero_v = fusion(doc, "Agujero_vertical", [av_paso, av_rebaje, av_cono, av_rebaje_sup])
    rejilla = matriz(doc, "Rejilla_agujeros", agujero_v, P("n_columnas"), P("n_filas"), P("paso_lego"))

    # --- 3.4 Agujeros horizontales ----------------------------------------------------------------
    r_h, r_al = P("d_agujero_h") + " / 2", P("d_alivio") + " / 2"
    z_eje = "%s + %s" % (P("z_base"), P("altura_eje_h"))
    l_reb = "%s + %s" % (P("prof_avellanado"), SOBRA)                       # rebaje, empezando fuera de la pared
    l_paso = "%s + %s + %s" % (P("prof_avellanado"), P("long_agujero_h"), SOBRA)
    fondo = "%s + %s" % (P("prof_avellanado"), P("long_agujero_h"))        # donde empieza el alivio

    # lateral izquierdo: eje +X, entra desde x_min
    x0 = "%s - %s" % (P("x_min"), SOBRA)
    li = fusion(doc, "Agujero_lateral", [
        cilindro(doc, "AgujeroL_avellanado", r_av, l_reb, x0, P("y_primera"), z_eje, "x"),
        cilindro(doc, "AgujeroL_paso", r_h, l_paso, x0, P("y_primera"), z_eje, "x"),
        cilindro(doc, "AgujeroL_alivio", r_al, P("long_alivio"), "%s + %s" % (P("x_min"), fondo), P("y_primera"), z_eje, "x"),
    ])
    lat_izq = matriz(doc, "Agujeros_lateral_izq", li, "1", P("n_filas"), P("paso_lego"))
    lat_der = doc.addObject("Part::Mirroring", "Agujeros_lateral_der")
    lat_der.Source = lat_izq; lat_der.Normal = V(1, 0, 0)
    expr(lat_der, Base__x="%s + %s / 2" % (P("x_min"), P("largo")))

    # trasera: eje -Y, entra desde y_max
    y_max = "%s + %s" % (P("y_min"), P("ancho"))
    y0 = "%s + %s" % (y_max, SOBRA)
    tr = fusion(doc, "Agujero_trasero", [
        cilindro(doc, "AgujeroT_avellanado", r_av, l_reb, P("x_primera"), y0, z_eje, "-y"),
        cilindro(doc, "AgujeroT_paso", r_h, l_paso, P("x_primera"), y0, z_eje, "-y"),
        cilindro(doc, "AgujeroT_alivio", r_al, P("long_alivio"), P("x_primera"), "%s - (%s)" % (y_max, fondo), z_eje, "-y"),
    ])
    trasera = matriz(doc, "Agujeros_trasera", tr, P("n_columnas"), "1", P("paso_lego"))

    taladros = doc.addObject("Part::Compound", "Taladros_LEGO")
    taladros.Links = [rejilla, lat_izq, lat_der, trasera]
    taladrado = corte(doc, "Cuerpo_taladrado", cuerpo, taladros)

    # --- 3.5 Logotipo grabado ---------------------------------------------------------------------
    final = taladrado
    if os.path.exists(LOGO):
        contornos = json.load(open(LOGO))
        caras = []
        exteriores = [c for c in contornos if _area(c) > 0]
        interiores = [c for c in contornos if _area(c) < 0]
        for ext in exteriores:
            w = Part.makePolygon([V(x, y, 0) for x, y in ext] + [V(ext[0][0], ext[0][1], 0)])
            cara = Part.Face(w)
            for h in interiores:
                if cara.isInside(V(h[0][0], h[0][1], 0), 1e-6, True):
                    wh = Part.makePolygon([V(x, y, 0) for x, y in h] + [V(h[0][0], h[0][1], 0)])
                    cara = cara.cut(Part.Face(wh))
            caras.append(cara)
        logo2d = doc.addObject("Part::Feature", "Logo_contorno")
        logo2d.Shape = Part.makeCompound(caras)
        expr(logo2d, Placement__Base__z="%s + %s" % (P("z_apoyo_placa"), SOBRA))
        logo3d = doc.addObject("Part::Extrusion", "Logo_volumen")
        logo3d.Base = logo2d; logo3d.DirMode = "Custom"; logo3d.Dir = V(0, 0, -1); logo3d.Solid = True
        expr(logo3d, LengthFwd="%s + %s" % (P("prof_logo"), SOBRA))
        final = corte(doc, "Cuerpo_con_logo", taladrado, logo3d)

    # --- 3.6 Pieza final, apoyada en z = 0 --------------------------------------------------------
    final.Label = "Carcasa_LEGO"
    expr(final, Placement__Base__z="-" + P("z_base"))

    # --- 3.7 Orden en el árbol --------------------------------------------------------------------
    g0 = doc.addObject("App::DocumentObjectGroup", "Bandeja_original"); g0.Label = "Bandeja_original"
    g0.addObjects([o for o in originales if not o.InList])
    doc.recompute()
    problemas = [(o.Name, list(o.State)) for o in doc.Objects if "Invalid" in o.State or "Error" in o.State]

    if App.GuiUp:
        for o in doc.Objects:
            if hasattr(o, "ViewObject") and o.ViewObject is not None and o.TypeId != "App::VarSet":
                try: o.ViewObject.Visibility = (o is final) or o.TypeId == "App::DocumentObjectGroup"
                except Exception: pass
        try:
            import FreeCADGui as Gui
            Gui.ActiveDocument.ActiveView.viewIsometric(); Gui.SendMsgToActiveView("ViewFit")
        except Exception: pass
    doc.save()
    return doc, final, problemas


def _area(c):
    return 0.5 * sum(c[i][0] * c[(i + 1) % len(c)][1] - c[(i + 1) % len(c)][0] * c[i][1] for i in range(len(c)))


def informar(texto):
    try:
        print(texto)
    except UnicodeEncodeError:                      # consolas sin UTF-8
        print(texto.encode("ascii", "replace").decode())
    App.Console.PrintMessage(texto + "\n") if App.GuiUp else None


if not getattr(App, "_carcasa_lego_en_curso", False):      # freecadcmd puede cargar el archivo dos veces
    App._carcasa_lego_en_curso = True
    doc, final, problemas = construir()
    s = final.Shape
    informar("RESULTADO guardado en: " + SALIDA)
    informar("RESULTADO pieza: valida=%s solidos=%d volumen=%.2f mm3" % (s.isValid(), len(s.Solids), s.Volume))
    informar("RESULTADO caja: x[%.3f, %.3f] y[%.3f, %.3f] z[%.3f, %.3f]" % (s.BoundBox.XMin, s.BoundBox.XMax, s.BoundBox.YMin, s.BoundBox.YMax, s.BoundBox.ZMin, s.BoundBox.ZMax))
    informar("RESULTADO operaciones con error: %s" % problemas)
    App._carcasa_lego_en_curso = False
