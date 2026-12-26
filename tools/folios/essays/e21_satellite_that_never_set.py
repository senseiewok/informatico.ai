# -*- coding: utf-8 -*-
"""Cross-Scale Essay ES.21 · The Satellite That Never Set.

A formula in a published package gives the size of a satellite's height angle and loses its sign, so a satellite
behind the Earth seems to be in the sky. This module holds the corrected formula, the formula as it stood in the
package (itur 0.5.1), the data behind the sky instrument, and the bilingual (EN / es-MX tu-form) essay.
Standard library only. Proof and data live in skills/essays/satellite-that-never-set/.
"""
from __future__ import annotations

import csv
import math
from pathlib import Path

CODE = "ES.21"
SLUG = "satellite-that-never-set"
PLATE_SLUG = "essay21"
RADIUS_KM = 6371.0
SKILL_DIR = Path(__file__).resolve().parents[3] / "skills" / "essays" / SLUG


def _ratio(distance_km: float, gap_deg: float) -> float:
    if not (math.isfinite(distance_km) and distance_km > RADIUS_KM and 0 <= gap_deg <= 180):
        raise ValueError("the satellite must be above the ground and the gap between 0 and 180 degrees")
    return RADIUS_KM / distance_km


def elevation(distance_km: float, gap_deg: float) -> float:
    """Height angle in degrees; negative below the horizon. Distance is from the Earth's center."""
    k, g = _ratio(distance_km, gap_deg), math.radians(gap_deg)
    return math.degrees(math.atan2(math.cos(g) - k, math.sin(g)))


def elevation_package(distance_km: float, gap_deg: float) -> float:
    """The same angle as coded in itur 0.5.1. It loses the sign; kept as the planted defect."""
    k, g = _ratio(distance_km, gap_deg), math.radians(gap_deg)
    return math.degrees(math.acos(min(1.0, math.sin(g) / math.sqrt(1 + k * k - 2 * k * math.cos(g)))))


def read_csv(name: str) -> list[dict[str, str]]:
    with (SKILL_DIR / name).open(encoding="utf-8", newline="") as fh:
        return list(csv.DictReader(fh))


def goddard_sky() -> list[list[int]]:
    """One list per half hour: direction (degrees), corrected height (tenths of a degree), received (0 or 1), repeated."""
    out: list[list[int]] = [[] for _ in range(48)]
    for row in read_csv("gps-heard-by-two-stations.csv"):
        if row["station"] == "GODE":
            high = elevation(float(row["distance_km"]), float(row["gap_deg"]))
            tenths = round(10 * high) or (1 if high > 0 else -1)
            out[int(row["half_hour"])] += [round(float(row["azimuth_deg"])) % 360, tenths, int(row["received"])]
    return out


def day_above_horizon() -> list[tuple[list[bool], list[bool]]]:
    """Space station, Hubble, Moon, Webb: for each minute of the day, above the horizon by NASA and by the package's formula."""
    seen: dict[str, tuple[list[bool], list[bool]]] = {}
    for name, key in (("space-station-from-madrid.csv", "station"), ("hubble-moon-webb-from-mexico-city.csv", "")):
        for row in read_csv(name):
            nasa, package = seen.setdefault(key or row["object"], ([], []))
            nasa.append(float(row["jpl_elevation_deg"]) > 0)
            package.append(elevation_package(float(row["distance_km"]), float(row["gap_deg"])) > 0)
    return [seen[k] for k in ("station", "hubble", "moon", "webb")]


ESSAY: dict = {
    "code": CODE,
    "slug": SLUG,
    "search_words": "space espacio satellites satélites gps nasa",
    "skill_dir": SLUG,
    "verifier": "verify_essay_satellite.py",
    "plate": PLATE_SLUG,
    "plate_slug": PLATE_SLUG,
    "date": "2026-12-24",
    "published": "2026-12-24",
    "instrument": {"kind": "gps_sky"},
    "instrument_kind": "gps_sky",
    "kicker_en": "Cross-Scale Essay · ES.21 · Movement VII · Space, Software & Proof",
    "kicker_es": "Ensayo entre Escalas · ES.21 · Movimiento VII · Espacio, Software y Demostración",
    "reading_time_en": "9 min read",
    "reading_time_es": "9 min de lectura",
    "seo": (
        "The Satellite That Never Set",
        "One formula kept every satellite in the sky all day. We checked it against a GPS receiver at NASA Goddard and proved the correction.",
        "El Satélite Que Nunca Se Ocultaba",
        "Una fórmula dejaba a cada satélite en el cielo todo el día. La comparamos con un receptor GPS en NASA Goddard y demostramos la corrección.",
    ),
    "title_en": "The Satellite That Never Set",
    "title_es": "El Satélite Que Nunca Se Ocultaba",
    "series_en": "One of three stories about answers that must never happen: a cooler, a satellite, a mountain.",
    "series_es": "Una de tres historias sobre respuestas que nunca deberían pasar: un enfriador, un satélite, una montaña.",
    "standfirst_en": (
        "Ask a computer how high a satellite is in your sky, and it should sometimes say: it isn't there, it is on the other side of the "
        "Earth. One formula never said so. We asked a radio receiver at NASA's Goddard Space Flight Center who was right."
    ),
    "standfirst_es": (
        "Pregúntale a una computadora qué tan alto está un satélite en tu cielo y a veces debería decir: no está, anda del otro lado de la "
        "Tierra. Una fórmula nunca lo decía. Le preguntamos a un receptor de radio del Centro Goddard de la NASA quién tenía razón."
    ),
    "card_dek_en": "A formula that forgot which way is down, a radio receiver that knew, and a proof you can check. Step through one real day of the sky.",
    "card_dek_es": "Una fórmula que olvidó dónde es abajo, un receptor de radio que sí lo sabía y una demostración que puedes revisar. Recorre un día real del cielo.",
    "plate_alt_en": "Two sky maps over Maryland at the same moment: ten GPS satellites above the horizon on the left, all 32 on the right",
    "plate_alt_es": "Dos mapas del cielo sobre Maryland en el mismo momento: diez satélites GPS sobre el horizonte a la izquierda, los 32 a la derecha",
    "plate_credit_en": "Picture: drawn by us from NOAA CORS Network data of December 10, 2026. Free to reuse with credit, CC BY 4.0.",
    "plate_credit_es": "Imagen: dibujada por nosotros con datos de la red NOAA CORS del 10 de diciembre de 2026. Puedes reutilizarla si das crédito, CC BY 4.0.",
    "plate_caption_en": "The same moment over Maryland. Left, the GPS satellites above the horizon. Right, the sky the package's formula draws.",
    "plate_caption_es": "El mismo momento sobre Maryland. A la izquierda, los satélites GPS sobre el horizonte. A la derecha, el cielo que dibuja la fórmula del paquete.",
    "predict": {
        "question_en": "The International Space Station circles the Earth about every hour and a half. In a whole day, how long is it above the horizon in Madrid?",
        "question_es": "La Estación Espacial Internacional le da la vuelta a la Tierra más o menos cada hora y media. En un día entero, ¿cuánto tiempo pasa sobre el horizonte de Madrid?",
        "answer": "a",
        "choices": [
            {"id": "a", "en": "About one hour in total.", "es": "Cerca de una hora en total."},
            {"id": "b", "en": "About half the day.", "es": "Cerca de medio día."},
            {"id": "c", "en": "All day.", "es": "Todo el día."},
        ],
        "explain_en": "It flies so low that only a small patch of the Earth can see it at any moment. On the day we checked, it was up for 65 of 1441 readings, one per minute. The formula in this story gives the third answer.",
        "explain_es": "Vuela tan bajo que en cada momento solo un pedazo pequeño de la Tierra puede verla. El día que revisamos estuvo arriba en 65 de 1441 lecturas, una por minuto. La fórmula de esta historia da la tercera respuesta.",
    },
    "sections": [
        {
            "id": "sec-question",
            "short_en": "The question",
            "short_es": "La pregunta",
            "h2_en": "Where Is It Right Now?",
            "h2_es": "¿Dónde Está Ahora Mismo?",
            "blocks": [
                {
                    "type": "p",
                    "en": (
                        "Before a dish can talk to a satellite, someone has to know how high to point it. Straight up is 90 degrees. The horizon is 0. "
                        "And when the Earth itself is in the way, the angle is below zero. The satellite is under your feet."
                    ),
                    "es": (
                        "Antes de que una antena pueda hablar con un satélite, alguien tiene que saber qué tan alto apuntarla. Justo arriba son 90 grados. El horizonte es 0. "
                        "Y cuando la Tierra misma estorba, el ángulo es menor que cero. El satélite está bajo tus pies."
                    ),
                },
                {
                    "type": "p",
                    "en": (
                        "The angle matters because the signal of a low satellite crosses much more air and rain than that of a high one. itur is a free Python package that "
                        "estimates how much signal is lost on the way. It is careful work, and it includes a small helper that works out the angle. We asked the helper an extreme question: "
                        "how high is a satellite that is exactly on the other side of the planet?"
                    ),
                    "es": (
                        "El ángulo importa porque la señal de un satélite bajo cruza mucho más aire y lluvia que la de uno alto. itur es un paquete gratuito de Python que "
                        "estima cuánta señal se pierde en el camino. Es un trabajo cuidadoso e incluye una pequeña función que calcula el ángulo. Le hicimos una pregunta extrema: "
                        "¿qué tan alto está un satélite que se encuentra justo del otro lado del planeta?"
                    ),
                },
                {
                    "type": "p",
                    "en": "It said 90 degrees. Directly overhead.",
                    "es": "Dijo 90 grados. Justo arriba de ti.",
                },
            ],
        },
        {
            "id": "sec-lost",
            "short_en": "The lost sign",
            "short_es": "El signo perdido",
            "h2_en": "How a Formula Forgets Which Way Is Down",
            "h2_es": "Cómo Olvida una Fórmula Dónde Queda Abajo",
            "blocks": [
                {
                    "type": "analogy",
                    "kicker_en": "Think of it this way",
                    "kicker_es": "Piénsalo así",
                    "paras": [(
                        "A friend is somewhere in your building. You know how far away they are in a straight line, and how far you would walk across your own floor to stand directly above or below them. From those two numbers you can work out how steep the line to them is, but not whether to take the stairs up or down. The picture stops there: a satellite also moves.",
                        "Una amiga está en algún lugar de tu edificio. Sabes qué tan lejos está en línea recta, y cuánto caminarías por tu propio piso para quedar justo arriba o abajo de ella. Con esos dos números puedes calcular qué tan empinada es la línea hacia ella, pero no si hay que subir o bajar las escaleras. Hasta ahí llega la comparación: un satélite además se mueve.",
                    )],
                },
                {
                    "type": "p",
                    "en": (
                        "The helper works from those two numbers. It divides the distance along the ground plane by the straight-line distance, and turns the result into an angle. "
                        "Up or down never enters the calculation, so it always answers up. The repair keeps the missing piece: how far the satellite is above or below the plane you stand on."
                    ),
                    "es": (
                        "La función trabaja con esos dos números. Divide la distancia a lo largo del plano del suelo entre la distancia en línea recta y convierte el resultado en un ángulo. "
                        "Arriba o abajo nunca entra en la cuenta, así que siempre responde arriba. La reparación conserva la pieza que faltaba: qué tanto está el satélite por encima o por debajo del plano donde estás de pie."
                    ),
                },
                {
                    "type": "equation",
                    "label_en": "The height angle, with its sign",
                    "label_es": "El ángulo de altura, con su signo",
                    "formula": "tan(E) = (cos γ − R/d) / sin γ",
                    "note_en": "E is the height angle. γ is the angle at the Earth's center between you and the point under the satellite. R is the Earth's radius and d is the satellite's distance from the center. When cos γ drops below R/d, the satellite has set. Where γ is 0 or 180 degrees, read it as straight up or straight down.",
                    "note_es": "E es el ángulo de altura. γ es el ángulo, en el centro de la Tierra, entre tú y el punto debajo del satélite. R es el radio de la Tierra y d es la distancia del satélite al centro. Cuando cos γ baja de R/d, el satélite ya se ocultó. Donde γ vale 0 o 180 grados, léela como justo arriba o justo abajo.",
                },
            ],
        },
        {
            "id": "sec-heard",
            "short_en": "Ask a receiver",
            "short_es": "Pregúntale a un receptor",
            "h2_en": "Ask Something That Was Listening",
            "h2_es": "Pregúntale a Quien Estaba Escuchando",
            "blocks": [
                {
                    "type": "p",
                    "en": (
                        "A formula should not be judged only by another formula. In Greenbelt, Maryland, a receiver of NASA's Goddard Space Flight Center listens to GPS satellites. Another one listens "
                        "at McDonald Observatory in Texas. The United States publishes what they hear, free for anyone. We took December 10, 2026, and checked every half hour: "
                        "where was each of the 32 GPS satellites, and did the receiver hear it?"
                    ),
                    "es": (
                        "A una fórmula no hay que juzgarla solo con otra fórmula. En Greenbelt, Maryland, un receptor del Centro Goddard de la NASA escucha satélites GPS. Otro escucha "
                        "en el Observatorio McDonald, en Texas. Estados Unidos publica lo que oyen, gratis para cualquiera. Tomamos el 10 de diciembre de 2026 y revisamos cada media hora: "
                        "¿dónde estaba cada uno de los 32 satélites GPS, y lo escuchó el receptor?"
                    ),
                },
                {
                    "type": "table",
                    "whole_words": True,
                    "caption_en": "GPS satellites in the sky by the package's formula, by the corrected one, and heard. Average of 48 checks through the day",
                    "caption_es": "Satélites GPS en el cielo según la fórmula del paquete, según la corregida y los que escuchó el receptor. Promedio de 48 revisiones a lo largo del día",
                    "headers_en": ["Receiver", "itur", "Corrected", "Heard"],
                    "headers_es": ["Receptor", "itur", "Corregida", "Escuchó"],
                    "rows": [
                        [("NASA Goddard, Maryland", "NASA Goddard, Maryland"), "32.0", "11.1", "10.0"],
                        [("McDonald Observatory, Texas", "Observatorio McDonald, Texas"), "32.0", "11.4", "11.0"],
                    ],
                },
                {
                    "type": "p",
                    "en": (
                        "The package's formula puts all 32 satellites in the sky at every check, over both places. GPS satellites ring the whole planet, so that cannot be. The corrected formula "
                        "finds about 11. When it puts a satellite more than 10 degrees up, the receivers heard it 863 times out of 864. When it says a satellite has set, neither receiver heard it. That happened 1989 times, without one exception."
                    ),
                    "es": (
                        "La fórmula del paquete pone a los 32 satélites en el cielo en cada revisión, sobre los dos lugares. Los satélites GPS rodean todo el planeta, así que eso no puede ser. La fórmula corregida "
                        "encuentra unos 11. Cuando pone un satélite a más de 10 grados de altura, los receptores lo escucharon 863 veces de 864. Cuando dice que un satélite ya se ocultó, ningún receptor lo escuchó. Eso pasó 1989 veces, sin una sola excepción."
                    ),
                },
                {
                    "type": "p",
                    "en": (
                        "Silence alone proves little, because trees, hills or the receiver's own settings can hide a satellite too. Hearing one is the strong evidence, "
                        "and in these checks every satellite they heard was one the corrected formula had in the sky. You can step through that day over Maryland in the Deep Lab on this page."
                    ),
                    "es": (
                        "El silencio por sí solo prueba poco, porque los árboles, los cerros o los ajustes del propio receptor también pueden esconder un satélite. Escuchar uno es la evidencia fuerte, "
                        "y en estas revisiones todos los que escucharon eran satélites que la fórmula corregida tenía en el cielo. Puedes recorrer ese día sobre Maryland en el Laboratorio Profundo de esta página."
                    ),
                },
            ],
        },
        {
            "id": "sec-sky",
            "short_en": "Four more travelers",
            "short_es": "Cuatro viajeros más",
            "h2_en": "The Space Station, Hubble, the Moon and Webb",
            "h2_es": "La Estación Espacial, Hubble, la Luna y Webb",
            "blocks": [
                {
                    "type": "p",
                    "en": (
                        "Then we tried things that fly much lower and much higher. NASA's Jet Propulsion Laboratory runs Horizons, a free service that calculates where objects in space appear from "
                        "places on Earth. We asked it about the same day, minute by minute: the space station seen from Madrid, and the rest from Mexico City."
                    ),
                    "es": (
                        "Luego probamos con cosas que vuelan mucho más bajo y mucho más alto. El Laboratorio de Propulsión a Chorro de la NASA ofrece Horizons, un servicio gratuito que calcula dónde se ven los objetos del espacio desde "
                        "distintos lugares de la Tierra. Le preguntamos por el mismo día, minuto a minuto: la estación espacial vista desde Madrid y el resto desde la Ciudad de México."
                    ),
                },
                {"type": "day_strips"},
                {
                    "type": "table",
                    "whole_words": True,
                    "caption_en": "Readings above the horizon, out of 1441 in one day, by NASA, by the corrected formula and by the package's",
                    "caption_es": "Lecturas sobre el horizonte, de 1441 en un día, según la NASA, según la fórmula corregida y según la del paquete",
                    "headers_en": ["Object", "NASA", "Corrected", "itur"],
                    "headers_es": ["Objeto", "NASA", "Corregida", "itur"],
                    "rows": [
                        [("Space station", "Estación espacial"), "65", "65", "1441"],
                        [("Hubble telescope", "Telescopio Hubble"), "93", "93", "1441"],
                        [("The Moon", "La Luna"), "599", "601", "1441"],
                        [("Webb telescope", "Telescopio Webb"), "748", "747", "1441"],
                    ],
                },
                {
                    "type": "p",
                    "en": (
                        "By the package's formula, the Moon never sets. The corrected one agrees with NASA except for a minute or two at rising and setting, and its angle is never off by more than 0.6 degrees. "
                        "It is not perfect because it treats the Earth as a smooth ball. The real Earth is slightly flattened, and Mexico City stands more than 2 kilometers above the sea."
                    ),
                    "es": (
                        "Según la fórmula del paquete, la Luna nunca se oculta. La corregida coincide con la NASA salvo por un minuto o dos al salir y al ocultarse, y su ángulo nunca se aparta más de 0.6 grados. "
                        "No es perfecta porque trata a la Tierra como una bola lisa. La Tierra real está un poco achatada, y la Ciudad de México está a más de 2 kilómetros sobre el nivel del mar."
                    ),
                },
            ],
        },
        {
            "id": "sec-nasa",
            "short_en": "How NASA does it",
            "short_es": "Cómo lo hace la NASA",
            "h2_en": "How NASA Does It, and Where It Shares It",
            "h2_es": "Cómo lo Hace la NASA y Dónde lo Comparte",
            "blocks": [
                {
                    "type": "p",
                    "en": (
                        "NASA's tools take another road. They keep the place where you stand and the satellite as two points in space, on an Earth with its flattened shape. Then they ask how much of the line between the points "
                        "runs along your local up. Up and down come out on their own, so there is no sign to lose."
                    ),
                    "es": (
                        "Las herramientas de la NASA toman otro camino. Guardan el lugar donde estás y el satélite como dos puntos en el espacio, sobre una Tierra con su forma achatada. Luego preguntan qué tanto de la línea entre los puntos "
                        "va en la dirección de tu arriba. Arriba y abajo salen solos, así que no hay signo que perder."
                    ),
                },
                {
                    "type": "p",
                    "en": (
                        "Starting from the space station's position in Horizons, we followed those steps and got its angles back to within 0.002 degrees. None of this is a secret. NASA gives away a toolkit called SPICE, with its documentation, "
                        "and anyone can ask Horizons a question from a web page. itur is not a NASA program. Its short formula is a fair choice for a quick estimate, once the sign is back."
                    ),
                    "es": (
                        "A partir de la posición de la estación espacial en Horizons, seguimos esos pasos y recuperamos sus ángulos con menos de 0.002 grados de diferencia. Nada de esto es secreto. La NASA regala un conjunto de herramientas llamado SPICE, con su documentación, "
                        "y cualquiera puede hacerle una pregunta a Horizons desde una página web. itur no es un programa de la NASA. Su fórmula corta es una opción razonable para una estimación rápida, una vez que recupera el signo."
                    ),
                },
            ],
        },
        {
            "id": "sec-proof",
            "short_en": "The proof",
            "short_es": "La demostración",
            "h2_en": "What the Proof Settles",
            "h2_es": "Lo Que Resuelve la Demostración",
            "blocks": [
                {
                    "type": "p",
                    "en": (
                        "Checking thousands of cases is good evidence, but there are always cases left over. So we wrote the argument in Lean, a program that accepts a proof only if every step follows. "
                        "This is the statement about the correction, copied from the file."
                    ),
                    "es": (
                        "Revisar miles de casos es buena evidencia, pero siempre quedan casos sin revisar. Por eso escribimos el argumento en Lean, un programa que acepta una demostración solo si cada paso se sigue del anterior. "
                        "Este es el enunciado sobre la corrección, copiado del archivo."
                    ),
                },
                {
                    "type": "lean",
                    "label_en": "The theorem, in Lean",
                    "label_es": "El teorema, en Lean",
                    "file": f"skills/essays/{SLUG}/SatelliteElevation.lean",
                    "theorem": "corrected_eq",
                    "link_en": "Open the full proof file on GitHub",
                    "link_es": "Abre el archivo completo de la demostración en GitHub",
                },
                {
                    "type": "p",
                    "en": (
                        "What the file settles: the package's formula is right for every satellite above your horizon, and wrong for every one below it. Two theorems say so. The first, shown above: take any satellite above the ground, so that k (the R/d from before) is between 0 and 1. Take any angle g (the γ from before), from right overhead to the far side of the planet. "
                        "Then the corrected formula gives exactly the angle whose sine is height divided by distance, which is what \"how high\" means here. The second: the package's formula always gives the size of that angle without its sign."
                    ),
                    "es": (
                        "Lo que deja resuelto el archivo: la fórmula del paquete acierta con todos los satélites sobre tu horizonte y falla con todos los que están debajo. Lo dicen dos teoremas. El primero, el de arriba: toma cualquier satélite por encima del suelo, de modo que k (el R/d de antes) esté entre 0 y 1. Toma cualquier ángulo g (el γ de antes), desde justo arriba hasta el otro lado del planeta. "
                        "Entonces la fórmula corregida da exactamente el ángulo cuyo seno es altura entre distancia, que es lo que aquí significa \"qué tan alto\". El segundo: la fórmula del paquete siempre da el tamaño de ese ángulo sin su signo."
                    ),
                },
                {
                    "type": "bridge",
                    "kicker_en": "What the proof does not say",
                    "kicker_es": "Lo que la demostración no dice",
                    "paras": [(
                        "It starts from that meaning of height, on a perfectly round Earth with nothing in the way. Real air bends radio waves slightly, so a satellite can be heard a little before it rises. The receivers and NASA's numbers are what tie the formula to the real sky.",
                        "Parte de ese significado de altura, en una Tierra perfectamente redonda y sin obstáculos. El aire real desvía un poco las ondas de radio, así que un satélite puede escucharse un poco antes de salir. Los receptores y los números de la NASA son los que conectan la fórmula con el cielo real.",
                    )],
                },
            ],
        },
        {
            "id": "sec-matters",
            "short_en": "Who should care",
            "short_es": "A quién le importa",
            "h2_en": "Who Needs to Know What Is Below the Horizon",
            "h2_es": "A Quién Le Importa Lo Que Está Bajo el Horizonte",
            "blocks": [
                {
                    "type": "p",
                    "en": (
                        "If you point a dish at a television satellite that hangs in one place, and you can see that place, nothing changes. The package's answer is right. The trouble starts when a program has to find out whether a satellite is up at all: "
                        "planning when a small satellite can send down its photos, counting how many satellites of a fleet cover a town, or drawing a map that reaches past the edge of the coverage."
                    ),
                    "es": (
                        "Si apuntas una antena a un satélite de televisión que se queda en un mismo lugar, y puedes ver ese lugar, nada cambia. La respuesta del paquete es correcta. El problema empieza cuando un programa tiene que averiguar si el satélite siquiera está arriba: "
                        "planear cuándo puede un satélite pequeño enviar sus fotos, contar cuántos satélites de una flota cubren un pueblo o dibujar un mapa que va más allá de la zona de cobertura."
                    ),
                },
                {
                    "type": "p",
                    "en": (
                        "A sensible safety habit is to throw away anything lower than 5 degrees. One of the package's own examples does it. With this formula that habit does not catch the problem. Over Maryland, 1405 readings passed the "
                        "5-degree test, and 926 of them were satellites on the wrong side of the horizon."
                    ),
                    "es": (
                        "Una costumbre sensata es descartar todo lo que esté a menos de 5 grados. Uno de los ejemplos del propio paquete lo hace. Con esta fórmula esa costumbre no detecta el problema. Sobre Maryland, 1405 lecturas pasaron la "
                        "prueba de los 5 grados, y 926 de ellas eran satélites del lado equivocado del horizonte."
                    ),
                },
                {
                    "type": "p",
                    "en": (
                        "We do not know of any link or mission this has harmed. On December 25, 2026, we offered a correction with a test as a draft pull request, a public way to propose a change. The people who maintain itur decide whether and how to use it. As of that day, nobody on the project had reviewed it."
                    ),
                    "es": (
                        "No sabemos de ningún enlace o misión que esto haya dañado. El 25 de diciembre de 2026 ofrecimos una corrección con una prueba como borrador de pull request, una forma pública de proponer un cambio. Quienes mantienen itur deciden si la usan y cómo. Hasta ese día, nadie del proyecto la había revisado."
                    ),
                },
                {
                    "type": "link",
                    "url": "https://github.com/inigodelportillo/ITU-Rpy/pull/229",
                    "en": "See the draft correction for itur",
                    "es": "Consulta el borrador de la corrección para itur",
                },
                {
                    "type": "link",
                    "url": "https://github.com/inigodelportillo/ITU-Rpy",
                    "en": "See the itur project on GitHub",
                    "es": "Consulta el proyecto itur en GitHub",
                },
            ],
        },
        {
            "id": "sec-yours",
            "short_en": "Your turn",
            "short_es": "Tu turno",
            "h2_en": "Go Outside and Check",
            "h2_es": "Sal y Compruébalo",
            "blocks": [
                {
                    "type": "p",
                    "en": (
                        "You can run this experiment. Look up when the space station next passes over your town in the evening, step outside, and watch a bright point cross the sky in a few minutes. Follow it down to the horizon, or until it fades into the Earth's shadow. "
                        "Either way, it does not stay up all day."
                    ),
                    "es": (
                        "Tú puedes hacer este experimento. Busca cuándo pasa la estación espacial sobre tu ciudad al anochecer, sal y mira cómo un punto brillante cruza el cielo en unos minutos. Síguelo hasta el horizonte, o hasta que se apague en la sombra de la Tierra. "
                        "De cualquier modo, no se queda arriba todo el día."
                    ),
                },
                {
                    "type": "p",
                    "en": (
                        "Then take the habit to your own work. Pick a formula and feed it a case where common sense already knows the answer: the far side of the Earth, an empty tank, a day with no wind. "
                        "An AI assistant asked the question that opened this page. What settled it was a receiver in Maryland, a proof checker, and a planet that is in the way."
                    ),
                    "es": (
                        "Después llévate la costumbre a tu propio trabajo. Elige una fórmula y dale un caso cuya respuesta ya conoce el sentido común: el otro lado de la Tierra, un tanque vacío, un día sin viento. "
                        "Un asistente de IA hizo la pregunta que abre esta página. La resolvieron un receptor en Maryland, un revisor de demostraciones y un planeta que estorba."
                    ),
                },
                {
                    "type": "link",
                    "url": "../bigger-cooler-cools-less/",
                    "en": "Another answer that should never happen: The Cooler That Got Worse as It Got Bigger",
                    "es": "Otra respuesta que nunca debería pasar: El Enfriador Que Empeoraba al Crecer",
                },
                {
                    "type": "link",
                    "url": "../air-pressure-rises-as-you-climb/",
                    "en": "And one that is right only at sea level: The Code Where Air Pressure Rises as You Climb",
                    "es": "Y una que acierta solo al nivel del mar: El Código Donde la Presión del Aire Sube al Subir",
                },
            ],
        },
    ],
    "boundary_en": "This page studies a formula. Do not use it to plan a real link or mission; use tracking data and tools made for that.",
    "boundary_es": "Esta página estudia una fórmula. No la uses para planear un enlace o una misión reales; usa datos de seguimiento y herramientas hechas para eso.",
    "sidenotes": [
        {
            "label_en": "What counts as heard",
            "label_es": "Qué cuenta como escuchado",
            "en": "The receiver's file holds a distance measurement for that satellite at that moment. Positions come from the orbit data the satellites themselves broadcast.",
            "es": "El archivo del receptor tiene una medición de distancia para ese satélite en ese momento. Las posiciones salen de los datos de órbita que transmiten los propios satélites.",
        },
        {
            "label_en": "Calculated, not watched",
            "label_es": "Calculado, no observado",
            "en": "Horizons gives calculated positions, not sightings. The receivers are the measured part of this page.",
            "es": "Horizons da posiciones calculadas, no avistamientos. Los receptores son la parte medida de esta página.",
        },
        {
            "label_en": "What has not been checked",
            "label_es": "Qué no se ha revisado",
            "en": "Two receivers and one day. No satellite engineer has reviewed this page yet.",
            "es": "Dos receptores y un solo día. Ningún ingeniero ni ingeniera de satélites ha revisado esta página todavía.",
        },
    ],
    "sources": [
        {
            "id": "ES21-SNAY2008",
            "citation": "Snay, R. A., & Soler, T. — Continuously Operating Reference Station (CORS): History, Applications, and Future Enhancements, Journal of Surveying Engineering 134(4), 95–104",
            "doi": "10.1061/(ASCE)0733-9453(2008)134:4(95)",
            "year": 2008,
            "role_en": "Describes the public network of receivers whose files we used.",
            "role_es": "Describe la red pública de receptores cuyos archivos usamos.",
        },
        {
            "id": "ES21-ACTON1996",
            "citation": "Acton, C. H. — Ancillary data services of NASA's Navigation and Ancillary Information Facility, Planetary and Space Science 44(1), 65–70",
            "doi": "10.1016/0032-0633(95)00107-7",
            "year": 1996,
            "role_en": "The NASA group behind SPICE, on the data services it offers.",
            "role_es": "El grupo de la NASA detrás de SPICE, sobre los servicios de datos que ofrece.",
        },
        {
            "id": "ES21-HORIZONS",
            "citation": "NASA Jet Propulsion Laboratory — Horizons System",
            "url": "https://ssd.jpl.nasa.gov/horizons/",
            "year": 2026,
            "role_en": "Calculated positions of the space station, Hubble, the Moon and Webb. Retrieved December 24, 2026.",
            "role_es": "Posiciones calculadas de la estación espacial, Hubble, la Luna y Webb. Consultado el 24 de diciembre de 2026.",
        },
        {
            "id": "ES21-CORS",
            "citation": "NOAA National Geodetic Survey — NOAA CORS Network, stations GODE and MDO1, December 10, 2026",
            "url": "https://geodesy.noaa.gov/CORS/",
            "year": 2026,
            "role_en": "What the two receivers recorded, and the orbit data the satellites broadcast.",
            "role_es": "Lo que registraron los dos receptores y los datos de órbita que transmitieron los satélites.",
        },
        {
            "id": "ES21-SPICE",
            "citation": "NASA Navigation and Ancillary Information Facility — SPICE Toolkit, routine azlcpo_c: azimuth and elevation of a target from a point on a body",
            "url": "https://naif.jpl.nasa.gov/pub/naif/toolkit_docs/C/cspice/azlcpo_c.html",
            "year": 2026,
            "role_en": "NASA's published way to get the same angle, with its documentation.",
            "role_es": "La manera publicada por la NASA de obtener el mismo ángulo, con su documentación.",
        },
        {
            "id": "ES21-ITUR",
            "citation": "ITU-Rpy (itur) 0.5.1 — function elevation_angle, source code",
            "url": "https://github.com/inigodelportillo/ITU-Rpy",
            "year": 2026,
            "role_en": "The package whose helper this page studies.",
            "role_es": "El paquete cuya función estudia esta página.",
        },
    ],
    "skill_path": f"skills/essays/{SLUG}/SKILL.md",
    "verifier_path": f"skills/essays/{SLUG}/verify_essay_satellite.py",
    "ai_line_en": (
        "AI contribution: an AI assistant found the lost sign, processed the receiver files, wrote the Lean proof and drafted this essay in both languages. "
        "The receivers, NASA's calculated positions and the Lean checker decided what is stated here."
    ),
    "ai_line_es": (
        "Contribución de IA: un asistente de IA encontró el signo perdido, procesó los archivos de los receptores, escribió la demostración en Lean y redactó este ensayo en ambos idiomas. "
        "Los receptores, las posiciones calculadas por la NASA y el revisor Lean decidieron lo que aquí se afirma."
    ),
}
