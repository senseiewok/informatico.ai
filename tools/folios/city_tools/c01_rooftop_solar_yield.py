# -*- coding: utf-8 -*-
"""City Tool C.01 — Rooftop solar annual electricity yield (rooftop-solar-yield)."""

from __future__ import annotations

C01_ROOFTOP_SOLAR_YIELD: dict = {
    "slug": "c01",
    "tool_id": "C.01",
    "date_published": "2026-12-22",
    "date_redated": "2026-12-22",
    "question_en": "How much electricity can the solar panels that fit on a roof supply across a year?",
    "question_es": "¿Cuánta electricidad pueden aportar en un año los paneles solares que caben en un techo?",
    "audience_en": "For architects, school and clinic builders, and building owners comparing grid-connected roof layouts before hiring an electrical and structural engineer.",
    "audience_es": "Para arquitectos, constructores de escuelas y clínicas, y propietarios de edificios que comparan opciones conectadas a la red eléctrica antes de contratar ingeniería estructural y eléctrica.",
    "seo": (
        "Rooftop Solar Annual Electricity Estimate (C.01)",
        "First-estimate calculator for annual grid-connected rooftop solar electricity yield (kWh/yr), with primary sources, clear limits, and open code.",
        "Estimación anual de electricidad solar en techo",
        "Calculadora de primera estimación de electricidad anual solar en techo conectado a la red (kWh/año), con fuentes primarias, límites y código.",
    ),
    "module": "rooftop-solar-yield.mjs",
    "python_twin": "rooftop_solar_yield.py",
    "inputs": [
        {
            "id": "roof_area_m2",
            "label_en": "Total roof area",
            "label_es": "Área total del techo",
            "unit": "m²",
            "min": 10,
            "max": 50000,
            "step": 1,
            "default": None,
        },
        {
            "id": "usable_roof_pct",
            "label_en": "Share of roof area that can hold unshaded panels",
            "label_es": "Porcentaje del techo donde caben paneles sin sombra",
            "unit": "%",
            "min": 5,
            "max": 95,
            "step": 1,
            "default": None,
        },
        {
            "id": "in_plane_irradiation_kwh_m2_yr",
            "label_en": "Annual solar irradiation on the panel plane",
            "label_es": "Irradiación solar anual en el plano de los paneles",
            "unit": "kWh/(m²·yr)",
            "min": 600,
            "max": 2600,
            "step": 10,
            "default": None,
        },
        {
            "id": "module_efficiency_pct",
            "label_en": "Panel conversion efficiency at Standard Test Conditions",
            "label_es": "Eficiencia de conversión del panel en condiciones estándar (STC)",
            "unit": "%",
            "min": 10.0,
            "max": 24.0,
            "step": 0.1,
            "default": 19.5,
            "source_en": "Alyami et al. (2025), Table 2: 19.5% monocrystalline silicon rooftop module (430 W, 144 cells; STC 1,000 W/m² and 25 °C per JRC PVGIS 5.3 Sec. 4.1)",
            "source_es": "Alyami et al. (2025), Tabla 2: 19.5 % en módulo de silicio monocristalino para techo (430 W, 144 celdas; STC de 1,000 W/m² y 25 °C según JRC PVGIS 5.3 Sec. 4.1)",
        },
        {
            "id": "system_loss_pct",
            "label_en": "Non-temperature balance-of-system losses (inverter, cables, dirt, aging)",
            "label_es": "Pérdidas del sistema no térmicas (inversor, cables, suciedad, envejecimiento)",
            "unit": "%",
            "min": 5.0,
            "max": 35.0,
            "step": 0.5,
            "default": 14.0,
            "source_en": "JRC PVGIS 5.3 User Manual, Sec. 4.1: 14% default grid-connected losses (cables, inverter, dirt/snow, aging; separate from temperature loss)",
            "source_es": "Manual de usuario JRC PVGIS 5.3, Sec. 4.1: 14 % por defecto en sistemas conectados a la red (cables, inversor, suciedad/nieve y envejecimiento; aparte de temperatura)",
        },
    ],
    "worked_example": {
        "roof_area_m2": 400,
        "usable_roof_pct": 30,
        "in_plane_irradiation_kwh_m2_yr": 1600,
        "module_efficiency_pct": 19.5,
        "system_loss_pct": 14.0,
    },
    "perspectives": [
        {
            "kind": "first_principles",
            "heading_en": "From unshaded panel area to alternating-current kilowatt-hours",
            "heading_es": "Del área útil de paneles a los kilowatts-hora de corriente alterna",
            "body_en": [
                "Photovoltaic (PV, light-to-electricity) modules are rated under Standard Test Conditions (STC): a constant 1,000 watts per square meter (1.0 kW/m²) of sunlight in the plane of the array at a 25 °C cell temperature. In Section 4.1 of the European Commission JRC Photovoltaic Geographical Information System (PVGIS 5.3) manual, installed peak direct-current capacity in kilowatt-peak (kWp) equals usable module area in square meters multiplied by declared conversion efficiency in percent divided by 100.",
                "Multiplying installed peak power by annual in-plane solar irradiation (in kWh per square meter per year, divided by 1.0 kW/m²) gives ideal annual STC energy before operating losses. Real rooftops deliver less: PVGIS 5.3 separates module temperature and low-irradiance losses (8% generic temperate temperature loss, and up to 15 °C hotter cells at 1,000 W/m² when airflow behind flush building-integrated panels is blocked) from balance-of-system losses between the modules and the utility grid (14% default for cables, inverters, dirt, occasional snow, and gradual aging). Across five Saudi Arabian cities spanning four warm-to-extremely-hot ASHRAE climate zones (0B to 3B), Alyami et al. (2025) report simulated rooftop temperature and low-irradiance losses of 8% to 15.4% (reported separately from 2.47% to 2.71% angular reflection and 0.84% to 1.36% spectral losses), which defines the two ends of this tool's range.",
            ],
            "body_es": [
                "Los módulos fotovoltaicos (PV, conversión de luz en electricidad) se clasifican en condiciones estándar de prueba (STC): una irradiancia constante de 1,000 watts por metro cuadrado (1.0 kW/m²) en el plano de los paneles a una temperatura de celda de 25 °C. Según la Sección 4.1 del manual del Sistema de Información Geográfica Fotovoltaica (PVGIS 5.3) del Centro Común de Investigación de la Comisión Europea, la potencia pico instalada en corriente continua (kWp) es igual al área útil de módulos en metros cuadrados multiplicada por la eficiencia declarada en porcentaje dividida entre 100.",
                "Al multiplicar esa potencia pico por la irradiación solar anual en el plano inclinado (en kWh por metro cuadrado al año, dividida entre 1.0 kW/m²) se obtiene la energía anual ideal antes de pérdidas operativas. En la práctica, PVGIS 5.3 separa las pérdidas térmicas y de baja irradiancia en el módulo (8 % como pérdida térmica genérica en climas templados, y celdas hasta 15 °C más calientes a 1,000 W/m² si no circula aire detrás del panel) de las pérdidas del resto del sistema hasta la red eléctrica (14 % por defecto en cables, inversores, suciedad, nieve ocasional y envejecimiento). En cinco ciudades de Arabia Saudita distribuidas en cuatro zonas climáticas cálidas ASHRAE (0B a 3B), Alyami et al. (2025) reportan pérdidas simuladas por temperatura y baja irradiancia entre 8 % y 15.4 % (reportadas aparte de 2.47 % a 2.71 % por ángulo y 0.84 % a 1.36 % espectrales), intervalo que fija los dos extremos de esta estimación.",
            ],
        },
        {
            "kind": "measured_evidence",
            "heading_en": "What multi-year metered plants actually deliver across climates",
            "heading_es": "Lo que entregan plantas medidas durante varios años en distintos climas",
            "body_en": [
                "In a five-year study (2016–2020) of 27 grid-connected PV plants (up to 1 megawatt electrical) across seven climate types in Turkey, Ozden (2022) measured monthly outdoor system efficiencies of 12% to 17% and full-year specific yields from 1,296.09 kWh/kWp (Kütahya-1 in 2020, 1,395 kWh/m² horizontal irradiation) to 1,718.51 kWh/kWp (Sivas-2 in 2020, seasonal 30°/10° tilt; 1,600 kWh/m² annual horizontal irradiation in Nevşehir, with 1,748.74 kWh/m² measured on the tilted plane at Nevşehir-3). Ozden also cites prior field studies reporting an 84% global grid-connected performance ratio in a four-year desert-maritime plant evaluated under IEC 61724, 74.73% in a semiarid tropical plant in India, and 76.5% clear-day performance ratio in hot Saharan Algeria.",
                "In our worked example (1,600 kWh/(m²·yr) in-plane irradiation and 14% balance-of-system loss), the model's effective performance ratio spans 72.8% to 79.1%, corresponding to 1,164 to 1,266 kWh per installed kWp. Field output drops below that band when dry-season dust accumulates without rain or cleaning (Ozden cites soiling losses from 0.03% after rain to 14.23% in dry dusty periods) or when DC array power exceeds AC inverter capacity and clips midday peaks.",
            ],
            "body_es": [
                "En un estudio de cinco años (2016–2020) sobre 27 plantas fotovoltaicas conectadas a la red (de hasta 1 megawatt eléctrico) en siete tipos de clima en Turquía, Ozden (2022) midió eficiencias exteriores mensuales entre 12 % y 17 % y rendimientos específicos anuales completos desde 1,296.09 kWh/kWp (Kütahya-1 en 2020, con 1,395 kWh/m² de irradiación horizontal) hasta 1,718.51 kWh/kWp (Sivas-2 en 2020, inclinación estacional de 30°/10°; 1,600 kWh/m² de irradiación horizontal anual en Nevşehir y 1,748.74 kWh/m² medidos en el plano inclinado de Nevşehir-3). Ozden también cita estudios previos de campo con una razón de rendimiento global conectada a la red de 84 % en una planta costera desértica evaluada cuatro años bajo IEC 61724, 74.73 % en una planta semiárida en India y 76.5 % en días despejados en el Sahara argelino.",
                "En nuestro ejemplo resuelto (1,600 kWh/(m²·año) en el plano del panel y 14 % de pérdidas no térmicas), el rendimiento global efectivo del modelo va de 72.8 % a 79.1 %, equivalente a entre 1,164 y 1,266 kWh por cada kWp instalado. La generación real cae por debajo de ese rango cuando se acumula polvo en temporada seca sin limpieza (Ozden cita pérdidas por suciedad desde 0.03 % tras lluvia hasta 14.23 % en periodos secos y polvosos) o cuando la potencia DC supera la capacidad AC del inversor y recorta los picos de mediodía.",
            ],
        },
        {
            "kind": "trade_off",
            "heading_en": "Upfront capital, roof shade, and daytime tariff mismatch",
            "heading_es": "Capital inicial, sombras cercanas y desfase con tarifas nocturnas",
            "body_en": [
                "Fitting more panels onto shaded roof zones lowers output per panel while paying full hardware cost. In a PVSyst simulation study at Universitas Multimedia Nusantara in Tangerang, Indonesia, Saputri, Robert, and Akbar (2024) simulated 480 polycrystalline modules (139.2 kWp across 798 m²) on an almost unshaded ~1,000 m² tower roof—giving a simulated 202 MWh/yr (3.98 kWh/kWp/day)—against 180 modules across 299 m² on a ~400 m² low parking roof shaded by trees and neighboring buildings, where simulated specific yield fell by 15% (to 3.38 kWh/kWp/day, 64.5 MWh/yr).",
                "Across 17 countries and regional averages from 2019 International Renewable Energy Agency data, Joshi et al. (2021) report residential installation capital costs from 840 to 3,874 USD/kW (levelized cost of electricity, LCOE, 40 to 280 USD/MWh over a 25-year lifetime, excluding storage and grid reinforcement), while PVGIS 5.3 models annual maintenance at 2% of initial system cost. Because unstored solar power arrives only in daylight, Saputri et al. had to value every simulated kilowatt-hour at Indonesia's daytime off-peak tariff rather than the 18:00–22:00 evening peak tariff, producing an 8.2-year simple financial payback.",
            ],
            "body_es": [
                "Colocar módulos adicionales en zonas sombreadas reduce la energía por panel pagando el mismo equipo. En un estudio de simulación con PVSyst en la Universidad Multimedia Nusantara en Tangerang, Indonesia, Saputri, Robert y Akbar (2024) simularon 480 módulos policristalinos (139.2 kWp en 798 m²) sobre el techo casi sin sombra de una torre de ~1,000 m² —con 202 MWh/año simulados (3.98 kWh/kWp/día)— frente a 180 módulos en 299 m² sobre un estacionamiento bajo de ~400 m² sombreado por árboles y edificios vecinos, donde el rendimiento simulado por kWp cayó 15 % (a 3.38 kWh/kWp/día, 64.5 MWh/año).",
                "Con datos de costos residenciales de 2019, Joshi et al. (2021) reportan costos de capital de instalación entre 840 y 3,874 USD/kW (costo nivelado de electricidad, LCOE, de 40 a 280 USD/MWh en 25 años de vida útil, sin incluir baterías ni refuerzos de red), mientras que PVGIS 5.3 estima el mantenimiento anual en 2 % del costo inicial. Como la generación sin baterías ocurre solo de día, Saputri et al. contabilizaron toda la energía ahorrada a tarifa diurna fuera de punta y no a la tarifa punta nocturna (18:00–22:00), obteniendo una recuperación de inversión de 8.2 años.",
            ],
        },
        {
            "kind": "who_is_reached",
            "heading_en": "Where technical potential sits versus who can finance and use a roof",
            "heading_es": "Dónde está el potencial técnico frente a quién puede financiar y usar un techo",
            "body_en": [
                "Joshi et al. (2021) find that 55% of global rooftop PV technical potential lies in lower-density settlements (< 500 people/km²) and that emerging economies such as India, Brazil, and Mexico combine high solar yield factors (1.5 to 2 PWh/yr per terawatt installed) with low uptake because of high upfront system costs and lack of credit.",
                "For a single city building, check local ownership and billing rules directly: whether the school, clinic, or tenant pays the electric meter and receives net-metering credits, whether roof waterproofing must be replaced before mounting 20-to-25-year racking, and whether shading from taller new development next door is protected under local zoning.",
            ],
            "body_es": [
                "Joshi et al. (2021) muestran que 55 % del potencial técnico mundial en techos se ubica en asentamientos de menor densidad (< 500 habitantes/km²) y que economías como India, Brasil y México combinan altos factores de rendimiento solar (1.5 a 2 PWh/año por terawatt instalado) con baja adopción debido a los altos costos iniciales del sistema y a la falta de crédito.",
                "En un edificio concreto, conviene verificar con datos locales quién recibe el beneficio: si la escuela, la clínica o las personas arrendatarias son titulares del medidor y reciben créditos de medición neta, si la impermeabilización del techo requiere renovación previa a un montaje de 20 a 25 años y si construcciones vecinas futuras podrían proyectar sombra.",
            ],
        },
        {
            "kind": "rule_of_thumb",
            "heading_en": "City-wide roof-share averages versus measuring one real roof",
            "heading_es": "Promedios urbanos de techo útil frente a medir un techo real",
            "body_en": [
                "Large-area studies reduce total building footprint to panel area with a regional rooftop scaling factor—Joshi et al. (2021) cite 0.30 (30%) for the European Union and 0.32 (32%) for the continental United States—and a thin-film baseline of 10 m² per 1 kWp (10% module efficiency). At 19.5% monocrystalline efficiency (Alyami et al. 2025), 1 kWp takes 5.13 m² of panel surface, nearly doubling peak capacity on the same usable area.",
                "That 30%–32% city-stock average is only a starting sketch when you have not yet drawn the roof plan. On one individual building, usable share parts ways widely with the regional mean: mechanical penthouses, skylights, parapets, fire setbacks, and inter-row tilt spacing can push usable share well below 30%, whereas an open, unshaded tower roof like Building C in Saputri et al. (2024) accommodated a simulated 798 m² of modules on ~1,000 m² (about 80%).",
            ],
            "body_es": [
                "Los estudios regionales reducen la huella total de techos mediante un factor de escala —Joshi et al. (2021) citan 0.30 (30 %) para la Unión Europea y 0.32 (32 %) para Estados Unidos continental— junto con una regla base de película delgada de 10 m² por cada 1 kWp (10 % de eficiencia). Con módulos monocristalinos de 19.5 % (Alyami et al. 2025), 1 kWp ocupa 5.13 m² de superficie de panel, casi el doble de potencia en la misma área útil.",
                "Ese promedio urbano de 30 %–32 % solo sirve como punto de partida antes de medir el plano de azotea. En un edificio individual la fracción real se aparta mucho del promedio: equipos de climatización, domos, pretiles, pasillos de seguridad y separación entre filas inclinadas pueden dejarla muy por debajo de 30 %, mientras que una azotea despejada como el Edificio C en Saputri et al. (2024) alojó en simulación 798 m² de módulos en ~1,000 m² (cerca de 80 %).",
            ],
        },
    ],
    "misleading_en": [
        "An annual kilowatt-hour sum hides night, winter, and grid outages. Solar panels produce zero electricity after sunset, drop sharply across multi-day cloud or dust episodes, and swing across the calendar: in Joshi et al. (2021), monthly rooftop potential in Western Europe varied by ±40% around its 183 TWh monthly mean (94 TWh in winter versus 255 TWh in summer).",
        "Even when annual rooftop generation equals a school or clinic's annual electric bill, the building is not self-sufficient. Matching daytime and summer solar generation to night and winter demand requires utility-grid balancing or dedicated energy storage (Joshi et al. 2021), and standalone battery systems in PVGIS 5.3 Section 6 drop to a conservative 0.67 whole-system performance ratio while losing uncaptured energy whenever batteries fill and leaving deficits when batteries reach their 20%–40% discharge cut-off. Treating an annual grid-connected kWh range as reliable power for clinical equipment, vaccine refrigeration, or outage backup would leave people exposed when power is needed most.",
    ],
    "misleading_es": [
        "Una suma anual en kilowatts-hora oculta la noche, el invierno y los apagones. Los paneles solares producen cero electricidad después del atardecer, caen drásticamente durante varios días nublados o con polvo y varían a lo largo del año: en Joshi et al. (2021), el potencial mensual en Europa Occidental osciló ±40 % alrededor de su media mensual de 183 TWh (94 TWh en invierno frente a 255 TWh en verano).",
        "Aunque la generación anual iguale el consumo anual en recibos de una escuela o clínica, el edificio no es autosuficiente. Cubrir la demanda nocturna e invernal con generación solar diurna requiere respaldo de la red eléctrica o almacenamiento dedicado (Joshi et al. 2021), y los sistemas aislados con baterías en PVGIS 5.3 Sección 6 bajan a una razón de rendimiento global conservadora de 0.67, además de perder excedentes cuando la batería se llena y dejar faltantes cuando alcanza su límite de descarga (20 %–40 %). Leer un rango anual conectado a la red como respaldo continuo para refrigeración médica o equipos críticos dejaría desprotegidas a las personas usuarias.",
    ],
    "limits_en": [
        "Do not use this estimate to size off-grid systems, outage backup, or battery storage for clinics, medicine or vaccine cold chains, medical devices, emergency lighting, or water supply.",
        "Do not use this estimate to judge roof structural safety: a licensed structural engineer must check dead weight, ballast, snow drift, and wind uplift (for example, local gust design loads) on the existing roof framing.",
        "Do not use this estimate for electrical safety or code design (cold-weather open-circuit string voltage, inverter current limits, conductor gauges, overcurrent protection, grounding, lightning protection, fire-fighter roof setbacks, or utility transformer capacity).",
        "Near-shading from trees, parapets, elevator penthouses, or neighboring buildings, row-to-row self-shading on tilted racks, snow cover, dry and dusty periods without rain or cleaning (up to 14.23% soiling loss cited in Ozden 2022), bifacial rear gain, and blocked rear airflow on flush building-integrated roofs (up to +15 °C module heating at 1,000 W/m² in PVGIS 5.3) are outside this scalar model.",
        "Financial bill savings do not follow proportionally from annual kWh unless your utility tariff credits exported daytime electricity at the same rate as evening and winter imports (Saputri et al. 2024).",
    ],
    "limits_es": [
        "No use esta estimación para dimensionar sistemas aislados, respaldo ante apagones ni baterías para clínicas, cadena de frío de vacunas o medicamentos, equipos médicos, iluminación de emergencia o bombeo de agua.",
        "No use esta estimación para evaluar seguridad estructural: un ingeniero estructural calificado debe verificar peso propio, lastre, nieve y succión por viento sobre la estructura real del techo.",
        "No use esta estimación para diseño o seguridad eléctrica (voltaje de circuito abierto en frío, límites de corriente del inversor, calibre de conductores, protecciones, puesta a tierra, pararrayos, pasillos contra incendio o capacidad del transformador).",
        "Quedan fuera de este cálculo escalar las sombras cercanas de árboles, pretiles o edificios vecinos, el autosombreado entre filas inclinadas, nieve acumulada, periodos secos y polvosos sin lluvia ni limpieza (hasta 14.23 % de pérdida por suciedad citada en Ozden 2022), ganancia bifacial trasera y montaje integrado sin ventilación posterior (hasta +15 °C a 1,000 W/m² en PVGIS 5.3).",
        "El ahorro económico en factura no es proporcional a los kWh anuales si la tarifa eléctrica paga o acredita las exportaciones diurnas por debajo del costo del consumo nocturno o invernal (Saputri et al. 2024).",
    ],
    "next_en": [
        "Measure the unobstructed roof plan—subtracting skylights, HVAC units, vents, parapets, shaded zones, fire-code access walkways, and inter-row spacing for tilted racks—to replace rough roof-share guesses with your building's usable panel area.",
        "Look up multi-year annual in-plane solar irradiation (kWh/(m²·yr)) and monthly winter-to-summer variation for your site's latitude, longitude, roof slope, and azimuth using an open satellite database such as JRC PVGIS.",
        "Take your roof drawings, recent 12-month hourly or monthly electric bills, and candidate module datasheet to a licensed structural engineer (for roof load and wind-uplift review), a licensed electrical engineer or qualified solar installer (for string, protection, and shading design), and your local electric utility or municipal permitting office.",
    ],
    "next_es": [
        "Mida el plano real de azotea —restando domos, equipos de climatización, ventilaciones, pretiles, zonas sombreadas, pasillos exigidos por normas contra incendio y separación entre filas inclinadas— para obtener el porcentaje real de techo útil.",
        "Consulte la irradiación solar anual en el plano inclinado (kWh/(m²·año)) y la variación mensual entre invierno y verano para la latitud, longitud, inclinación y orientación del sitio en una base abierta de radiación satelital como JRC PVGIS.",
        "Lleve los planos del techo, los recibos eléctricos de 12 meses y la ficha técnica del panel a un ingeniero estructural calificado (cargas muertas y viento), a un ingeniero electricista o instalador acreditado (sombras, cadenas y protecciones) y a la empresa eléctrica u oficina municipal de permisos.",
    ],
    "sources": [
        {
            "label": "European Commission JRC, PVGIS 5 User Manual (PVGIS 5.3), Sections 3, 4.1, and 6",
            "url": "https://joint-research-centre.ec.europa.eu/photovoltaic-geographical-information-system-pvgis/using-pvgis-5/pvgis-5-user-manual_en",
            "takes_en": "1.0 kW/m² (1,000 W/m² at 25 °C) STC irradiance definition and area-efficiency peak power equation (power = area * efficiency / 100), 14% default grid-connected balance-of-system loss, 8% generic temperate temperature loss, +15 °C restricted-airflow heating note, 2%/yr maintenance cost assumption, and 0.67 off-grid performance ratio",
            "takes_es": "Definición STC de 1.0 kW/m² (1,000 W/m² a 25 °C) y ecuación área-eficiencia (potencia = área * eficiencia / 100), 14 % por defecto de pérdidas del sistema conectado a red, 8 % de pérdida térmica templada, nota de +15 °C sin ventilación trasera, 2 %/año de mantenimiento y razón de rendimiento de 0.67 en sistemas aislados",
        },
        {
            "label": "Joshi, S., Mittal, S., Holloway, P., Shukla, P. R., Ó Gallachóir, B., & Glynn, J. (2021). High resolution global spatiotemporal assessment of rooftop solar photovoltaics potential for renewable electricity generation. Nature Communications, 12, 5738 (CC BY 4.0)",
            "url": "https://www.ebi.ac.uk/europepmc/webservices/rest/PMC8492708/fullTextXML",
            "takes_en": "10% thin-film lower efficiency bound (10 m² per kWp), 0.30 EU-27 and 0.32 continental US regional rooftop scaling factors (and absence of a single global building factor), ±40% Western Europe monthly seasonal swing (94 to 255 TWh around 183 TWh), and 2019 residential CAPEX (840–3,874 USD/kW) and credit-access findings",
            "takes_es": "Límite inferior de eficiencia de 10 % en película delgada (10 m² por kWp), factores regionales de techo útil de 0.30 (UE-27) y 0.32 (EE. UU. continental), variación estacional mensual de ±40 % en Europa Occidental (94 a 255 TWh) y rangos de inversión inicial (840–3,874 USD/kW) y acceso a financiamiento",
        },
        {
            "label": "Ozden, T. (2022). A countrywide analysis of 27 solar power plants installed at different climates. Scientific Reports, 12, 746 (DOI 10.1038/s41598-021-04551-7, CC BY 4.0)",
            "url": "https://www.ebi.ac.uk/europepmc/webservices/rest/PMC8760320/fullTextXML",
            "takes_en": "Five-year metered outdoor efficiencies (12%–17%) and full-year specific yields (1,296.09 to 1,718.51 kWh/kWp; 1,600 kWh/m² annual horizontal irradiation in Nevşehir and 1,748.74 kWh/m² measured tilted at Nevşehir-3), inverter DC-to-AC clipping note (up to 20% oversizing), and cited field performance ratios (84% four-year IEC 61724 desert-maritime plant, 74.73% semiarid India, 76.5% clear-day Saharan Algeria) and dry-period soiling losses (0.03%–14.23%)",
            "takes_es": "Eficiencias exteriores medidas durante cinco años (12 %–17 %) y rendimientos específicos anuales (1,296.09 a 1,718.51 kWh/kWp; 1,600 kWh/m² de irradiación horizontal anual en Nevşehir y 1,748.74 kWh/m² inclinados en Nevşehir-3), nota sobre recorte del inversor y razones de rendimiento de campo citadas (84 % en planta costera desértica bajo IEC 61724, 74.73 % en India semiárida y 76.5 % en días despejados en Argelia) con pérdidas por suciedad (0.03 %–14.23 %)",
        },
        {
            "label": "Alyami, S. H., Ashraf, N., Alyami, F. M., & Alhamami, A. (2025). Energy assessment of BIPV system in code-compliant residential building in cooling-dominated climates. PLOS ONE, 20(3), e0318786 (DOI 10.1371/journal.pone.0318786, CC BY 4.0)",
            "url": "https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11906090/fullTextXML",
            "takes_en": "19.5% default monocrystalline silicon rooftop module efficiency (Table 2, 430 W, 144 cells) and the 8% to 15.4% simulated rooftop temperature and low-irradiance loss range across five Saudi Arabian cities in four ASHRAE climate zones 0B–3B (reported separately from 2.47%–2.71% angular and 0.84%–1.36% spectral losses)",
            "takes_es": "Eficiencia por defecto de 19.5 % en módulo monocristalino para techo (Tabla 2, 430 W, 144 celdas) y rango simulado de 8 % a 15.4 % de pérdidas por temperatura y baja irradiancia en cinco ciudades de cuatro zonas ASHRAE 0B–3B (reportadas aparte de pérdidas angulares de 2.47 %–2.71 % y espectrales de 0.84 %–1.36 %)",
        },
        {
            "label": "Saputri, F. R., Robert, N., & Akbar, A. M. (2024). Assessment of the viability of photovoltaic system implementation on the New Media Tower of Universitas Multimedia Nusantara using PVSyst software: A feasibility study. PLOS ONE, 19(12), e0314922 (DOI 10.1371/journal.pone.0314922, CC BY 4.0)",
            "url": "https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11623462/fullTextXML",
            "takes_en": "PVSyst-simulated single-building open-roof packing contrast (798 m² array on ~1,000 m² unshaded tower roof, 202 MWh/yr, 3.98 kWh/kWp/day) versus 15% simulated specific-yield drop on a tree- and building-shaded parking roof (299 m² on ~400 m², 64.5 MWh/yr, 3.38 kWh/kWp/day) and daytime off-peak vs. nighttime peak tariff mismatch (8.2-year simple payback without storage)",
            "takes_es": "Contraste simulado en PVSyst entre azotea despejada (798 m² de paneles en ~1,000 m², 202 MWh/año, 3.98 kWh/kWp/día) y caída simulada de 15 % por sombras cercanas en techo bajo de estacionamiento (299 m² en ~400 m², 64.5 MWh/año, 3.38 kWh/kWp/día), además del desfase entre generación diurna y tarifa punta nocturna (recuperación simple en 8.2 años sin baterías)",
        },
    ],
}
