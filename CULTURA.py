import tkinter as tk
from tkinter import messagebox, filedialog, simpledialog
import os
import shutil
import json
from datetime import datetime
import webbrowser
import functools
import hashlib
import uuid
try:
    from PIL import Image, ImageTk
    PIL_AVAILABLE = True
except Exception:
    PIL_AVAILABLE = False

# Intentar cargar pyttsx3 para TTS; si no está disponible, se seguirá sin TTS
try:
    import pyttsx3
    TTS_AVAILABLE = True
except Exception:
    pyttsx3 = None
    TTS_AVAILABLE = False

# Diccionario de idiomas / Aru Pariwana
IDIOMAS = {
    "Castellano": {
        "titulo": "PERÚ CULTURAL",
        "inicio": "Inicio",
        "regiones": "Regiones",
        "idiomas": "Idiomas",
        "cuentos": "Cuentos y leyendas",
        "narracion": "Narración",
        "culturas": "Culturas",
        "textilerias": "Textilería y arte textil",
        "sitios": "Sitios históricos",
        "abrir": "Abrir",
        "cuentos_btn": "Cuentos",
        "mapa": "Mapa",
        "exportar": "Exportar",
        "escuchar": "Escuchar",
        "ver_lista": "Ver lista de cuentos",
        "bienvenida": "Bienvenido a Perú Cultural",
        "desc_inicio": "Selecciona 'Regiones' para explorar las 25 regiones del Perú con cuentos, textilería y sitios históricos."
    },
    "Quechua": {
        "titulo": "PIRUW SAPAQ LIQI KIPU",
        "inicio": "Qallariy",
        "regiones": "Suyu",
        "idiomas": "Rimay",
        "cuentos": "Willakuy",
        "narracion": "Willakuy T'ipi",
        "culturas": "Kawsay",
        "textilerias": "Aqsu Pichay",
        "sitios": "Paqarin Tiyu",
        "abrir": "Qallarin",
        "cuentos_btn": "Willakuy",
        "mapa": "Qala Luruq",
        "exportar": "Ama Qicharin",
        "escuchar": "Uyarin",
        "ver_lista": "Willakuy Liqu Qawarisun",
        "bienvenida": "Allinllachu Piruw Sapaq Liqi Kipuman",
        "desc_inicio": "Suyu takisqa qawarisunki chaywanmi 25 piruw suyukuna liqi kipuwan, aqsu pichaywan."
    },
    "Aymara": {
        "titulo": "PIRWA SAPXAÑ KUNA",
        "inicio": "Qallañ",
        "regiones": "Suyu",
        "idiomas": "Arunkaña",
        "cuentos": "Aruskipaña",
        "narracion": "Aruskipaña Jach'a",
        "culturas": "Kunasaña",
        "textilerias": "Aksu Thaki",
        "sitios": "Timpu Taqui",
        "abrir": "Aknaqaña",
        "cuentos_btn": "Aruskipaña",
        "mapa": "Taypi Lurana",
        "exportar": "Apxaraki",
        "escuchar": "Anqañ",
        "ver_lista": "Aruskipaña Jisk'i Amuyt'aña",
        "bienvenida": "Allintu Pirwa Sapxañ Kunaman",
        "desc_inicio": "Suyu thikunaka amuyt'añamti, chaymanta 25 pirwa suyukuna sapxañ kunakiwa."
    }
    ,
    "Shipibo": {
        "titulo": "Jakon Perú",
        "inicio": "Jakon",
        "regiones": "Jakon jema",
        "idiomas": "Jakon shinan",
        "cuentos": "Jakon jema ikin",
        "narracion": "Jakon ikin shinan",
        "culturas": "Jakon jema shinan",
        "textilerias": "Jakon jema piri",
        "sitios": "Jakon jema jema",
        "abrir": "Jakon jema",
        "cuentos_btn": "Ikin",
        "mapa": "Jakon mapa",
        "exportar": "Jakon jema exportar",
        "escuchar": "Jakon jema nane",
        "ver_lista": "Ikin jema lista",
        "bienvenida": "Jakon Perú jema",
        "desc_inicio": "Jakon jema 25 región ikin, piri, jema jema."
    }
}

# Datos ampliados de las 25 regiones del Perú
REGIONES_DATA = {
    "Amazonas": {
        "emoji": "🌳",
        "descripcion": "Selvas altas y valles andinos; riqueza de biodiversidad y tradiciones awajún y huambisa.",
        "cuentos": [
            "La Culebra del Río Utcubamba",
            "El Espíritu de las Cataratas de Gocta"
        ],
        "videos": [
            {
                "titulo": "Catarata de Gocta - La Cascada Perdida",
                "video_id": "pL8r7Z4qKQE"
            },
            {
                "titulo": "Comunidades Awajún de Amazonas",
                "video_id": "8Qe5j0K1xPQ"
            }
        ],
        "narracion": "Cuenta la leyenda que en las aguas de Gocta habita un guardián que protege a quienes respetan la selva. Una joven curandera entabló diálogo con él y aprendió a curar enfermedades que ni la ciencia entendía, devolviendo equilibrio al valle.",
        "cuentos_full": [
            "La Culebra del Río Utcubamba\n\nHace generaciones, cuando los ríos aún hablaban, una enorme culebra de escamas brillantes protectora de la pesca recorría las aguas del Utcubamba. Un chico curioso se perdió en la selva y la culebra, en lugar de hacerle daño, le mostró senderos seguros y le enseñó qué plantas curaban las fiebres. De regreso, el joven compartió ese conocimiento y su comunidad aprendió a vivir respetando el río.",
            "El Espíritu de las Cataratas de Gocta\n\nEn Gocta, las voces del agua dicen que una guardiana canta por las noches. Una curandera escuchó la canción y, siguiendo sus acordes, halló un remedio para sanar a los niños que sufrían de tos. Desde entonces, la comunidad celebra ofrendas para agradecer a la catarata y cuidar la selva que los sostiene."
        ],
        "culturas": ["Chachapoyas", "Awajún"],
        "textilerias": ["Tejidos de lana de alpaca del alto Amazonas", "Bordados con motivos forestales"],
        "sitios": ["Catarata de Gocta", "Kuélap"]
    },
    "Áncash": {
        "emoji": "🏔️",
        "descripcion": "Cordillera Blanca y pueblos altoandinos con fuerte tradición en música y tejido de lana.",
        "cuentos": ["El Alpamayo que susurra", "La Señora de Huaraz"],
        "videos": [
            {
                "titulo": "Cordillera Blanca de Áncash",
                "video_id": "K2v5e3J9mRw"
            },
            {
                "titulo": "Huaraz y sus Tradiciones Andinas",
                "video_id": "bHjQ4kL7nPm"
            }
        ],
        "narracion": "En las noches claras, los pastores dicen oír la voz del Alpamayo. Un pastor siguió el canto y halló una prenda tejida por los nevados: un poncho que cura el frío del alma.",
        "cuentos_full": [
            "El Alpamayo que susurra\n\nCuentan que el Alpamayo no solo es un monte, sino un viejo guardián que a veces baja su voz en forma de viento. Un pastor oyó el susurro en una noche sin luna y siguió los sonidos hasta encontrar un claro donde las piedras formaban un tejido natural. Con él tejió abrigo para su familia y desde entonces sus canciones aliviaron el desconsuelo del pueblo.",
            "La Señora de Huaraz\n\nEn Huaraz se dice que una mujer aparece en la niebla para guiar a quienes se han perdido. Una vez, un viajero la siguió y encontró un valle escondido donde aprendió antiguas técnicas de tejido; al volver, enseñó a su pueblo a usar tintes de montaña."
        ],
        "culturas": ["Recuay", "Chavín (influencia)"],
        "textilerias": ["Ponchos de lana de alpaca", "Tintes naturales de montaña"],
        "sitios": ["Huaraz", "Parque Nacional Huascarán"]
    },
    "Apurímac": {
        "emoji": "⛰️",
        "descripcion": "Tierras de historia guerrera y música de charango; importante tradición oral y festiva.",
        "cuentos": ["La Doncella de Andahuaylas", "El Cóndor y la Luna"],
        "videos": [
            {
                "titulo": "Andahuaylas: Tradiciones Apurimeñas",
                "video_id": "mK2pL8nQrVx"
            },
            {
                "titulo": "Música del Charango Peruano",
                "video_id": "tU5sJ7pW2Ky"
            }
        ],
        "narracion": "La doncella que tejía en la orilla del río tejió un telar que atrapó al viento. Con él enseñó a su comunidad a proteger sus semillas y cantos.",
        "cuentos_full": [
            "La Doncella de Andahuaylas\n\nHabía una vez una joven hilandera cuyo tejido parecía recordar el color del crepúsculo. Cuando los invasores llegaron, ella escondió en sus telas las semillas y los cantos del pueblo. Años después, sus tejidos permitieron reconstruir tradiciones perdidas y así la comunidad celebró la memoria de sus ancestros.",
            "El Cóndor y la Luna\n\nUn cóndor y la luna discutían quién cuidaba mejor las noches. La luna, preocupada, pidió a un pastor que tejiera una ofrenda. El condor, emocionado, les trajo lluvia el año de sequía y el valle aprendió a compartir sus dones."
        ],
        "culturas": ["Chanca", "Inca en su expansión"],
        "textilerias": ["Bordados con iconografía local", "Chuspas y mantas ceremoniales"],
        "sitios": ["Andahuaylas", "Mollepata"]
    },
    "Arequipa": {
        "emoji": "🌋",
        "descripcion": "La Ciudad Blanca rodeada de volcanes; tradición gastronómica y textil con lana de camélidos.",
        "cuentos": ["El Misti y la Dama Blanca", "La Momia Juanita"],
        "narracion": "Se cuenta que la Dama Blanca cuida de los volcanes. Un joven lava piedras y descubre en ellas símbolos de antiguos tejedores, que guían su arte.",
        "cuentos_full": [
            "El Misti y la Dama Blanca\n\nEl Misti escuchó una voz que hablaba desde la nieve; era la Dama Blanca, que pidió a los habitantes cuidar el agua y las cosechas. Un joven, curioso, halló en las piedras señales de antiguos tejedores y aprendió a bordar los relatos del volcán. Desde entonces, su comunidad honra la montaña en cada festividad.",
            "La Momia Juanita\n\nRelatan que Juanita fue una ofrenda enviada por el altiplano. Su historia cruzó generaciones: los artesanos tomaron su recuerdo para enseñar a los jóvenes las técnicas sagradas del tejido y la preparación de alimentos ceremoniales."
        ],
        "culturas": ["Collagua", "Cabana"],
        "textilerias": ["Mantas de alpaca", "Bordados coloniales"],
        "sitios": ["Plaza de Armas de Arequipa", "Valle del Colca"],
        "videos": [
            {
                "titulo": "El Volcán Misti y Arequipa",
                "video_id": "eL8R6l5Nxj0"
            },
            {
                "titulo": "Valle del Colca: Textilería y Condores",
                "video_id": "PvyMlR7dGKY"
            }
        ]
    },
    "Ayacucho": {
        "emoji": "🕯️",
        "descripcion": "Cuna de artes populares: retablos, bordados y tradiciones andinas con fuerte legado histórico.",
        "cuentos": ["Las Piedras que Hablan", "El Niño de Quinua"],
        "narracion": "Un artesano de Quinua esculpió retablos que cobraron voz y contaron historias de ancestros; su pueblo recuperó memorias olvidadas.",
        "cuentos_full": [
            "Las Piedras que Hablan\n\nEn Quinua, un escultor descubrió que las piedras del cerro murmuraban nombres de abuelos. Con paciencia, talló retablos que contaron la historia de su pueblo. La gente volvió a recordar los bailes y los oficios, y las plazas se llenaron de música.",
            "El Niño de Quinua\n\nUn niño curioso encontró en la plaza un juego de cuentas que pertenecía a un ancestro. Al unirlas, el pueblo volvió a recomponer relatos y volvió a celebrar las cosechas con alegría."
        ],
        "culturas": ["Wari", "Chanka"],
        "textilerias": ["Retablos en miniatura", "Tejidos sarhua"],
        "sitios": ["Plaza de Ayacucho", "Ayacucho colonial"],
        "videos": [
            {
                "titulo": "Retablos de Ayacucho: Arte Popular",
                "video_id": "QkT7ZwZiOzQ"
            },
            {
                "titulo": "Textilería Sarhua - Ayacucho",
                "video_id": "M8d1K7I1gag"
            }
        ],
        "videos": [
            {
                "titulo": "Retablos de Ayacucho: Arte Popular Peruano",
                "video_id": "dQw4w9WgXcQ"
            },
            {
                "titulo": "Textilería y Bordados de Ayacucho",
                "video_id": "jNQXAC9IVRw"
            }
        ]
    },
    "Cajamarca": {
        "emoji": "🏞️",
        "descripcion": "Valles y andenería; reconocida por su historia prehispánica y fiestas populares.",
        "cuentos": ["La Dama de Cumbe", "El Tesoro de Cajamarca"],
        "videos": [
            {
                "titulo": "Baños del Inca de Cajamarca",
                "video_id": "vH4mT7uV1Aw"
            },
            {
                "titulo": "Historia Colonial de Cajamarca",
                "video_id": "wI5nU8vW2Bx"
            }
        ],
        "narracion": "La Dama de Cumbe protege las aguas termales. Un viajero agradecido dejó su poncho y la comunidad ganó prosperidad y nuevas técnicas de tejido.",
        "cuentos_full": [
            "La Dama de Cumbe\n\nDicen que una dama cuida las termas y guía a quienes llegan con respeto. Un viajero que sanó gracias a las aguas enseñó a tejer con nuevos nudos. Así la comunidad fusionó técnicas y renovó sus festividades.",
            "El Tesoro de Cajamarca\n\nMás que oro, el tesoro era el conocimiento ancestral: los artesanos hallaron antiguos diseños en cerámica y retomaron tradiciones que habían sido olvidadas por generaciones."
        ],
        "culturas": ["Cajamarca prehispánica"],
        "textilerias": ["Mantillas bordadas", "Tejidos con motivos andinos"],
        "sitios": ["Baños del Inca", "Centro Histórico de Cajamarca"]
    },
    "Callao": {
        "emoji": "⚓",
        "descripcion": "Puerto marítimo con identidad cosmopolita y tradiciones de marineros, influencias afroperuanas.",
        "cuentos": ["El Faro y la Sirena", "La Canoa que No se Hundió"],
        "videos": [
            {
                "titulo": "El Callao: Puerto del Perú",
                "video_id": "vP3zT8fQ1Rx"
            },
            {
                "titulo": "Música Afroperuana del Callao",
                "video_id": "nY6kW9sX2Lt"
            }
        ],
        "narracion": "Los marineros del Callao cuentan de una sirena que protegía las embarcaciones. Un pescador rescató su canto y la bahía quedó bendecida con pesca abundante.",
        "cuentos_full": [
            "El Faro y la Sirena\n\nUna sirena cuidaba la entrada de la bahía y un farero solitario escuchó su canto. Juntos guiaron a las embarcaciones durante tormentas y enseñaron a la gente a respetar el mar. Así la comunidad celebró su vínculo con las olas.",
            "La Canoa que No se Hundió\n\nUna pequeña canoa venció una gran tempestad porque cada pasajero contó una historia para calmar las aguas. Desde entonces, las historias de marineros se cuentan antes de zarpar."
        ],
        "culturas": ["Afroperuana", "Marinera"],
        "textilerias": ["Bandas y trajes festivos", "Bordados del Callao"],
        "sitios": ["La Punta", "Fortaleza del Real Felipe"]
    },
    "Cusco": {
        "emoji": "🦙",
        "descripcion": "Corazón del Tawantinsuyo; mezcla de ruinas, costumbres andinas y un rico patrimonio textil.",
        "cuentos": ["Manco Cápac y Mama Ocllo", "El Tesoro del Qoricancha"],
        "narracion": "En tiempos antiguos, los tejedores de Chinchero soñaron diseños que luego fueron leídos en las estrellas; esos patrones protegieron cosechas y familias.",
        "cuentos_full": [
            "Manco Cápac y Mama Ocllo\n\nRelatan que los fundadores enseñaron a la gente a sembrar y a contar las historias del origen. Las comunidades aprendieron a honrar la tierra con tejidos y cantos que mantienen el equilibrio entre la gente y el paisaje.",
            "El Tesoro del Qoricancha\n\nNo era solo oro: el tesoro era el saber. Un joven aprendiz encontró inscripciones que lo llevaron a recuperar técnicas de tejido y astronomía, devolviendo a su pueblo una práctica ancestral."
        ],
        "culturas": ["Inca", "Killke", "Wari"],
        "textilerias": ["Chinchero", "Awanas", "Bordados de Pisac"],
        "sitios": ["Machu Picchu", "Qoricancha"],
        "videos": [
            {
                "titulo": "Machu Picchu: Maravilla del Mundo",
                "video_id": "Jqc_UMcYwV4"
            },
            {
                "titulo": "Textilería de Chinchero - Cusco",
                "video_id": "7Hgmaa6T6hM"
            },
            {
                "titulo": "Qoricancha: Templo del Sol Inca",
                "video_id": "O5PkPqwWXBQ"
            }
        ]
    },
    "Huancavelica": {
        "emoji": "⛏️",
        "descripcion": "Región minera y altoandina con tradiciones textiles y tonadas ancestrales.",
        "cuentos": ["El Minero y la Montaña", "La Flor de Pampa"],
        "videos": [
            {
                "titulo": "Textilería de Huancavelica",
                "video_id": "qM3rK9wL2Ej"
            },
            {
                "titulo": "Tonadas Andinas de Huancavelica",
                "video_id": "pZ7vN5mY1Ws"
            }
        ],
        "narracion": "Un minero halla una flor en una veta de mineral; su comunidad aprendió a tejer con semillas y cantar para las cosechas.",
        "cuentos_full": [
            "El Minero y la Montaña\n\nUn minero encontró una flor que crecía entre las rocas. La cuidó y la comunidad interpretó su presencia como señal de abundancia. Desde entonces, los cantos del trabajo minero se han mezclado con las melodías del tejido.",
            "La Flor de Pampa\n\nLa pampa floreció tras una promesa de cuidado y reciprocidad entre la gente y la tierra; los ancianos enseñaron nuevos motivos para bordar en mantas ceremoniales."
        ],
        "culturas": ["Andina local"],
        "textilerias": ["Chullos y mantas de lana", "Tintes con corteza"]
    },
    "Huánuco": {
        "emoji": "🌄",
        "descripcion": "Zona de transición entre la sierra y la selva, con ricas tradiciones agrícolas y festivas.",
        "cuentos": ["El Puente de Piedra", "La Laguna de los Deseos"],
        "videos": [
            {
                "titulo": "Kotosh: Santuario Antiguo de Huánuco",
                "video_id": "sA2hT8mL3Bq"
            },
            {
                "titulo": "Tradiciones de Huánuco",
                "video_id": "uC5pK7rW9Dn"
            }
        ],
        "narracion": "El puente que conecta dos comunidades fue tejido con ofrendas; desde entonces nadie olvida su origen y la unión se celebra cada año.",
        "cuentos_full": [
            "El Puente de Piedra\n\nDos comunidades separadas por un río unieron sus manos para crear un puente. Cada piedra llevaba un recuerdo. Con el tiempo, el puente se convirtió en símbolo de alianza y los tejidos que acompañan la fiesta recuerdan ese pacto.",
            "La Laguna de los Deseos\n\nLa laguna concede deseos a quien deja una ofrenda honesta. Una niña humilde ofreció cantos en lugar de joyas y la laguna devolvió bienestar a su pueblo."
        ],
        "culturas": ["Amarilis-local", "Huánuco prehispánico"],
        "textilerias": ["Aguayos huanuqueños", "Bordados con pictogramas"],
        "sitios": ["Kotosh", "Parque de Pillco"]
    },
    "Ica": {
        "emoji": "🏜️",
        "descripcion": "Costa desértica famosa por la vitivinicultura, las líneas de Nazca (cercanas) y tradiciones costeras.",
        "cuentos": ["La Viña Encantada", "El Viento de Paracas"],
        "videos": [
            {
                "titulo": "Líneas de Nazca - Misterio del Desierto",
                "video_id": "dF9qH3rJ2Km"
            },
            {
                "titulo": "Vitivinicultura de Ica",
                "video_id": "wE7sL4nX1Vp"
            }
        ],
        "narracion": "Los viñedos cuentan historias de antiguas cosechas; un joven viticultor recuperó una cepa ancestral que cambió el sabor del valle.",
        "cuentos_full": [
            "La Viña Encantada\n\nEn un viñedo dormido, un ancestro dejó en la tierra semillas olvidadas. Un joven agricultor las plantó y nacieron vides con un dulzor especial. La comunidad volvió a celebrar la vendimia con cantos y danzas antiguas.",
            "El Viento de Paracas\n\nEl viento trae recuerdos del mar y de los viajeros. Una mujer escuchó relatos en la brisa y bordó los relatos en su mantón, creando diseños que contaban viajes y ofrendas al mar."
        ],
        "culturas": ["Paracas (influencia)", "Ica-litoral"],
        "textilerias": ["Fibras de totora (en costas cercanas)", "Bordados festivos"],
        "sitios": ["Desierto de Huacachina", "Paracas y Reserva Nacional"]
    },
    "Junín": {
        "emoji": "🏞️",
        "descripcion": "Región de puna y ceja de selva; hogar de la histórica Batalla de Junín y tradiciones que mezclan montes y lagunas.",
        "cuentos": ["El Cóndor de Junín", "La Laguna Mágica"],
        "videos": [
            {
                "titulo": "Laguna de Junín - Ecosistema Andino",
                "video_id": "cG4mU2tR5Fs"
            },
            {
                "titulo": "Batalla de Junín: Historia Peruana",
                "video_id": "jV8wP3sY1Ht"
            }
        ],
        "narracion": "Un cóndor guía a una familia a una laguna secreta; allí aprenden a pescar con arte tradicional y a cantar nuevas melodías.",
        "cuentos_full": [
            "El Cóndor de Junín\n\nUn cóndor anciano mostró a un joven pasto y agua cuando la sequía amenazó. A cambio, la gente prometió cuidar la puna. Desde entonces, los tejidos llevan plumas y motivos que recuerdan esa ayuda.",
            "La Laguna Mágica\n\nLa laguna aparece una vez cada generación para mostrar reflejos de ancestros. Quienes la visitan vuelven con canciones nuevas que enriquecen la memoria colectiva."
        ],
        "culturas": ["Yanesha (en selva), andinas locales"],
        "textilerias": ["Ponchos de altura", "Tejidos de lana de vicuña en pequeñas comunidades"],
        "sitios": ["Laguna de Junín", "Sitios de la batalla de Junín"]
    },
    "La Libertad": {
        "emoji": "🏺",
        "descripcion": "Costa y sierra con fuerte herencia mochica y chimú; artesanía en cerámica y metalurgia.",
        "cuentos": ["Naylamp y la Fundación", "El Señor de Sipán"],
        "narracion": "Los antiguos constructores de Chan Chan dejaron relatos en cerámica; un niño al reconstruir una vasija aprendió a leer símbolos del pasado.",
        "cuentos_full": [
            "Naylamp y la Fundación\n\nLa llegada de Naylamp fue contada en cantos y representada en cerámica. Un artesano que restauró vasijas devolvió historias al pueblo y reavivó técnicas de cerámica y tejido ceremonial.",
            "El Señor de Sipán\n\nLa tumba no solo contenía oro, sino historias de liderazgo. Los artesanos retomaron diseños antiguos para honrar a los ancestros y enseñaron a los jóvenes a trabajar la plata y el tejido ritual."
        ],
        "culturas": ["Mochica", "Chimú"],
        "textilerias": ["Tintes y fibras marinas", "Vestimentas rituales"],
        "sitios": ["Chan Chan", "Huacas del Sol y la Luna"],
        "videos": [
            {
                "titulo": "Chan Chan: Patrimonio de la Humanidad",
                "video_id": "5LJ7Bfj0L1Q"
            },
            {
                "titulo": "Huacas del Sol y la Luna - Trujillo",
                "video_id": "xFpL5eQ5W8w"
            }
        ]
    },
    "Lambayeque": {
        "emoji": "🛡️",
        "descripcion": "Región con legado mochica y sicán; conocida por tumbas y orfebrería.",
        "cuentos": ["El Señor de Sipán", "El Tesoro de Sicán"],
        "videos": [
            {
                "titulo": "Tumbas Reales de Sipán",
                "video_id": "fH9cJ2mK4Lx"
            },
            {
                "titulo": "Cultura Sicán: Orfebrería Antigua",
                "video_id": "gQ5nL8pR2Vs"
            }
        ],
        "narracion": "En una tumba ancestral, se hallaron relatos grabados en oro; los artesanos locales retomaron técnicas perdidas para honrar a los ancestros.",
        "cuentos_full": [
            "El Señor de Sipán\n\nCuando apareció el Señor de Sipán, los artesanos aprendieron antiguos motivos de orfebrería y los incorporaron en telas ceremoniales. Las historias contadas en las tumbas guiaron la recuperación de saberes.",
            "El Tesoro de Sicán\n\nMás que objetos, el tesoro era conocimiento: el pueblo recuperó prácticas de trabajo en metal y en fibras que fortalecieron la identidad local."
        ],
        "culturas": ["Mochica", "Sicán"],
        "textilerias": ["Bordados de Monsefú", "Tejidos ceremoniales"],
        "sitios": ["Museo Tumbas Reales de Sipán", "Sicán"]
    },
    "Lima": {
        "emoji": "🌆",
        "descripcion": "Capital y región litoral; mezcla de culturas, gastronomía, arte urbano y patrimonio colonial.",
        "cuentos": ["La Lunita de Barranco", "El Secreto del Centro Histórico"],
        "narracion": "En los callejones de Lima, una vieja farola guarda mensajes de generaciones. Un trovador los canta y la ciudad recuerda sus raíces cada noche.",
        "cuentos_full": [
            "La Lunita de Barranco\n\nEn Barranco, una lámpara guarda poemas de antaño. Un poeta joven encontró esas frases y las convirtió en canciones que recogen historias de migración y barrio."
            ,"El Secreto del Centro Histórico\n\nEl centro revela secretos a quienes caminan despacio: inscripciones en balcones contaron historias de familias obreras y mestizas. Los artistas urbanos las transformaron en murales que cuentan la vida de la ciudad."
        ],
        "culturas": ["Lima colonial", "Afroperuana"],
        "textilerias": ["Bordados limeños", "Tejidos populares"],
        "sitios": ["Centro Histórico", "Museo Larco"],
        "videos": [
            {
                "titulo": "Centro Histórico de Lima - Patrimonio",
                "video_id": "mR4xP3o7t4E"
            },
            {
                "titulo": "Barranco: Cultura y Arte Urbano",
                "video_id": "oCQAkN3xQ8c"
            }
        ]
    },
    "Loreto": {
        "emoji": "🛶",
        "descripcion": "Selva amazónica extensa; ríos enormes, pueblos indígenas y extraordinaria biodiversidad.",
        "cuentos": ["La Madre de las Aguas", "El Hombre que Caminó por el Río"],
        "narracion": "Los sabios de la selva cuentan cómo las corrientes enseñan a escuchar. Un joven viaja por el Amazonas aprendiendo lenguas y curaciones.",
        "cuentos_full": [
            "La Madre de las Aguas\n\nLa Madre de las Aguas protege a quienes respetan la selva. Una curandera viajó por ríos y encontró plantas medicinales que ayudaron a su gente. Sus relatos enseñaron a cuidar la biodiversidad.",
            "El Hombre que Caminó por el Río\n\nUn viajero navegó por semanas y fue guiado por cantos que emergían del agua. Aprendió a escuchar y a traducir historias que ayudan a entender los ciclos de la pesca y la siembra."
        ],
        "culturas": ["Kichwa", "Yagua"],
        "textilerias": ["Cestería de fibras naturales", "Pinturas corporales tradicionales"],
        "sitios": ["Iquitos", "Reserva Pacaya Samiria"],
        "videos": [
            {
                "titulo": "Amazonas Peruana: Biodiversidad Infinita",
                "video_id": "e8FjWwCqPgI"
            },
            {
                "titulo": "Comunidades Indígenas de la Amazonia",
                "video_id": "bVaR3sUWXiU"
            }
        ]
    },
    "Madre de Dios": {
        "emoji": "🌿",
        "descripcion": "Selva baja con reservas naturales como Tambopata; tradición extractiva y conservación.",
        "cuentos": ["El Jaguar y la Luna", "El Guardián de la Selva"],
        "videos": [
            {
                "titulo": "Reserva Tambopata: Biodiversidad",
                "video_id": "hT4bM6uS3Jw"
            },
            {
                "titulo": "Comunidades Nativas de Madre de Dios",
                "video_id": "iU9sN7vW5Kp"
            }
        ],
        "narracion": "Guardias de la selva comparten relatos para proteger especies. Una comunidad recuperó un sendero ceremonial y plantó árboles sagrados.",
        "cuentos_full": [
            "El Jaguar y la Luna\n\nUn jaguar y la luna se reunieron en la ribera para pactar un cuidado: el jaguar conservaría la caza responsable y la luna brindaría noches claras para la pesca. La gente aprendió a vivir en equilibrio.",
            "El Guardián de la Selva\n\nUn anciano cuidó un sendero ceremonial que conectaba comunidades; su sabiduría permitió restaurar rutas de intercambio y proteger especies amenazadas."
        ],
        "culturas": ["Nativos amazónicos"],
        "textilerias": ["Tejidos de fibras de palma", "Arte en semillas"],
        "sitios": ["Tambopata", "Puerto Maldonado"]
    },
    "Moquegua": {
        "emoji": "🍇",
        "descripcion": "Región costera y andina, conocida por su cocina y vitivinicultura en altura.",
        "cuentos": ["La Viña de los Ancestros", "El Valle del Vino"],
        "videos": [
            {
                "titulo": "Vitivinicultura de Moquegua",
                "video_id": "jV6xP8lT2Qr"
            },
            {
                "titulo": "Gastronomía Moqueguana",
                "video_id": "kW7yZ3mN9Hr"
            }
        ],
        "narracion": "En Moquegua los viejos viñedos cuentan historias de migración y sabores; un enólogo rescata recetas familiares y las comparte en festivales.",
        "cuentos_full": [
            "La Viña de los Ancestros\n\nUna vieja viña guardaba técnicas pasadas de generación en generación. Un joven la retomó y organizó ferias donde se contaban los relatos del vino y sus ceremonias.",
            "El Valle del Vino\n\nLas familias del valle guardaban recetas de fermentación. Al compartirlas, la región recuperó fiestas colectivas que fortalecieron la identidad local."
        ],
        "culturas": ["Tiahuanaco (influencia)", "Andina local"],
        "textilerias": ["Bordados de valle", "Mantillas festivas"],
        "sitios": ["Sitios prehispánicos de Torata", "Bodegas tradicionales"]
    },
    "Pasco": {
        "emoji": "🪨",
        "descripcion": "Altiplano minero y puna, con tradiciones pastoriles y fiestas de altitud.",
        "cuentos": ["El Tesoro de la Puna", "La Mujer de Sal"],
        "videos": [
            {
                "titulo": "Bosque de Piedras de Huayllay",
                "video_id": "lX8aB4cD7Fm"
            },
            {
                "titulo": "Pastoreo en la Puna de Pasco",
                "video_id": "mY9dE5fG2Lw"
            }
        ],
        "narracion": "Pastores de la puna cuentan de mujeres que guardan salinas. Al compartir sus historias, la comunidad protege recursos y celebra su identidad.",
        "cuentos_full": [
            "El Tesoro de la Puna\n\nLo valioso no eran las riquezas, sino saberes sobre las salinas y pastoreo. Un grupo de pastores difundió prácticas que aseguraron el sustento colectivo.",
            "La Mujer de Sal\n\nSe dice que una mujer cuidaba las salinas y enseñaba respeto por la tierra. Su leyenda inspiró telas y mantas que recuerdan su ejemplo."
        ],
        "culturas": ["Andina local"],
        "textilerias": ["Ponchos rústicos", "Telas para festividades"],
        "sitios": ["Bosque de piedras de Huayllay", "Cerro de Pasco"]
    },
    "Piura": {
        "emoji": "☀️",
        "descripcion": "Costa norte con playas, gastronomía y fuerte tradición artesanal en sombreros y bordados.",
        "cuentos": ["La Dama de la Playa", "El Sombrero Volador"],
        "narracion": "Los artesanos de sombreros incrustan historias en la paja toquilla; un joven aprendiz devuelve el honor a su familia con un diseño nuevo.",
        "cuentos_full": [
            "La Dama de la Playa\n\nEn las orillas, una dama aparece para guiar a quienes pescan con respeto. Sus consejos se convirtieron en motivos bordados que cuentan tiempos de abundancia y aprendizaje.",
            "El Sombrero Volador\n\nUn sombrero se elevó en un ventarrón, llevando mensajes de un pueblo a otro. Las gentes interpretaron su regreso como señal de unidad y hoy se canta esa memoria en festivales."
        ],
        "culturas": ["Tallán", "Moche (influencia)", "Costera"],
        "textilerias": ["Sombrero de paja toquilla", "Bordados de Sullana"],
        "sitios": ["Catacaos", "Manglares de Tumbes (cercano)"],
        "videos": [
            {
                "titulo": "Sombrero de Paja Toquilla - Piura",
                "video_id": "TvPkF7i1R7w"
            },
            {
                "titulo": "Artesanía y Tradición en Piura",
                "video_id": "YbZc2HcEvU4"
            }
        ]
    },
    "Puno": {
        "emoji": "🌊",
        "descripcion": "Altiplano lacustre: lago Titicaca, comunidades aimaras y quechuas con música y tejido andino.",
        "cuentos": ["La Sirena del Titicaca", "El Origen de los Uros"],
        "narracion": "Los isleños de Taquile cantan y tejen para recordar su alianza con el lago; un visitante aprendió a tejer y se convirtió en protector del agua.",
        "cuentos_full": [
            "La Sirena del Titicaca\n\nLa sirena cuida las aguas y protege a quienes respetan la madre laguna. Un pescador que prometió proteger el lago recibió en sueño los patrones para tejer mantas que ahora recuerdan ese juramento.",
            "El Origen de los Uros\n\nLos Uros narran cómo las islas flotantes nacieron de la necesidad y la creatividad: con totora y paciencia se construyeron hogares que preservan una forma única de vida."
        ],
        "culturas": ["Tiahuanaco (influencia)", "Aymara", "Quechua"],
        "textilerias": ["Taquile - UNESCO", "Chullos y aguayos"],
        "sitios": ["Lago Titicaca", "Islas flotantes de los Uros"]
        ,
        "videos": [
            {
                "titulo": "Taquile: Tejedores del Lago Titicaca",
                "video_id": "k4GgT3DvH3E"
            },
            {
                "titulo": "Islas Flotantes de los Uros - Puno",
                "video_id": "xKOk1NZQTEA"
            },
            {
                "titulo": "Tradiciones del Lago Titicaca",
                "video_id": "Yx_c5w0QMBU"
            }
        ]
    },
    "San Martín": {
        "emoji": "🌿",
        "descripcion": "Transición entre selva y sierra; tradición agrícola y biodiversidad, con comunidades awajún y kichwa.",
        "cuentos": ["La Flor Gigante", "El Héroe de la Nieve"],
        "videos": [
            {
                "titulo": "Agricultura en San Martín",
                "video_id": "nZ5eH8iJ1Ks"
            },
            {
                "titulo": "Tarapoto: Joya de la Selva",
                "video_id": "oA6fI9jK2Pt"
            }
        ],
        "narracion": "Campesinos y agricultores celebran el ciclo del café con danzas; las historias del bosque enseñan a cuidar la tierra.",
        "cuentos_full": [
            "La Flor Gigante\n\nUna flor que apareció una temporada hizo florecer nuevas cosechas. Las familias la cuidaron y enseñaron a las nuevas generaciones a conservar bosques y semillas.",
            "El Héroe de la Nieve\n\nEn un año de heladas, un campesino improvisó cobertores con tejidos antiguos y salvó la siembra; su nombre quedó en canciones del cafetal."
        ],
        "culturas": ["Yurakare", "Kichwa"],
        "textilerias": ["Cestería", "Estampados con pigmentos naturales"],
        "sitios": ["Tarapoto", "Ahuashiyacu"]
    },
    "Tacna": {
        "emoji": "🇵🇪",
        "descripcion": "Región fronteriza con fuerte sentimiento cívico; tradiciones festivas y gastronomía fronteriza.",
        "cuentos": ["La Bandera que Volvió", "El Viaje del Comerciante"],
        "videos": [
            {
                "titulo": "Tacna: La Heroica Ciudad Fronteriza",
                "video_id": "pB7gK1lM3Uq"
            },
            {
                "titulo": "Tradiciones de Tacna",
                "video_id": "qC8hL2mN4Vr"
            }
        ],
        "narracion": "Cuentan que la bandera trae prosperidad a quienes la cuidan; una mujer joven la restauró y revitalizó un festival antiguo.",
        "cuentos_full": [
            "La Bandera que Volvió\n\nUna bandera perdida fue restaurada por una joven que aprendió a coser con las abuelas. Su gesto devolvió orgullo y la comunidad celebró con danzas y ofrendas.",
            "El Viaje del Comerciante\n\nHistorias de comerciantes fronterizos muestran cómo se compartieron sabores y técnicas; un relato sobre honestidad se convirtió en enseñanza para los jóvenes."
        ],
        "culturas": ["Aymara (influencia)", "Costera"],
        "textilerias": ["Tejidos de frontera", "Mantas ceremoniales"],
        "sitios": ["Batería de Orgóñez", "Arica-Tacna (pasajes históricos)"]
    },
    "Tumbes": {
        "emoji": "🐚",
        "descripcion": "Costa tropical con manglares y pesquería tradicional; influencias africanas y mestizas en música y cocina.",
        "cuentos": ["La Isla de las Conchas", "El Pescador y la Luna"],
        "videos": [
            {
                "titulo": "Manglares de Tumbes - Ecosistema",
                "video_id": "rD9iN3oP5Ws"
            },
            {
                "titulo": "Pesca Tradicional de Tumbes",
                "video_id": "sE1jO4pQ6Xt"
            }
        ],
        "narracion": "Pescadores de Tumbes relatan noches donde la luna guía redes; una marea cambiante dejó una red de historias que cruzan generaciones.",
        "cuentos_full": [
            "La Isla de las Conchas\n\nEn la isla, las conchas guardan mensajes de quienes vivieron allí. Las mujeres que trabajan la costa recogen diseños que cuentan migraciones y cambios de clima.",
            "El Pescador y la Luna\n\nUna luna enorme guió a un pescador hacia una pesca milagrosa cuando compartió su captura con los vecinos. La generosidad se volvió norma y se celebra en las redes comunitarias."
        ],
        "culturas": ["Manglares-costero"],
        "textilerias": ["Telas ligeras de costa", "Bordados marinos"],
        "sitios": ["Manglares de Tumbes", "Isla de los Pájaros"]
    },
    "Ucayali": {
        "emoji": "🌊",
        "descripcion": "Selva oriental, ríos caudalosos y comunidades indígenas con tradición oral muy viva.",
        "cuentos": ["El Gran Pez de Ucayali", "La Mujer que Hablaba con los Árboles"],
        "videos": [
            {
                "titulo": "Río Ucayali: El Corazón de la Selva",
                "video_id": "tF2kP5qR7Yu"
            },
            {
                "titulo": "Comunidades Shipibo-Konibo",
                "video_id": "uG3lQ6rS8Zv"
            }
        ],
        "narracion": "Relatos del río enseñan a navegar con respeto; una guía ancestral mostró rutas olvidadas y cantos que salvan vidas.",
        "cuentos_full": [
            "El Gran Pez de Ucayali\n\nUn pez enorme salvó a pescadores durante una crecida. Los ancianos contaron cómo el respeto por el agua trae protección; hoy los pescadores siguen esos rituales.",
            "La Mujer que Hablaba con los Árboles\n\nUna sabedora escuchaba a los árboles y supo dónde plantar para no agotar los suelos. Sus consejos se convirtieron en enseñanzas para la gestión sostenible del bosque."
        ],
        "culturas": ["Shipibo-Conibo", "Asháninka (influencia)"],
        "textilerias": ["Trazos geométricos shipibo", "Cestería y pinturas corporales"],
        "sitios": ["Pucallpa", "Río Ucayali"]
    }
}


class PeruCulturalApp:
    def __init__(self, root):
        self.root = root
        self.root.title("PERÚ CULTURAL — Explorador de Regiones 🇵🇪")
        self.root.geometry("1400x800")
        
        # Cargar logo si existe
        self.logo_image = None
        logo_path = os.path.join(os.getcwd(), 'logo.png')
        if os.path.exists(logo_path) and PIL_AVAILABLE:
            try:
                self.logo_image = Image.open(logo_path)
            except Exception:
                pass
        self.root.configure(bg="#f7f3ee")

        # Variables de acceso
        self.usuario_correcto = "JHOSELYN"
        self.contrasena_correcta = "PERU CULTURAL"
        self.logged_in = False
        
        # Variables de idioma y TTS
        self.idioma_actual = "Castellano"
        self.tts_engine = None
        if TTS_AVAILABLE:
            try:
                self.tts_engine = pyttsx3.init()
            except Exception:
                self.tts_engine = None

        # Interfaz
        self.mostrar_login()
        # Estado de vista actual para permitir recarga al cambiar idioma
        self.current_view = 'login'
        self.current_region = None

    def mostrar_login(self):
        for w in self.root.winfo_children():
            w.destroy()

        login_frame = tk.Frame(self.root, bg="#fffaf0", padx=30, pady=30)
        login_frame.place(relx=0.5, rely=0.5, anchor="center")

        # Mostrar logo si está disponible, sino usar emoji
        if self.logo_image:
            logo_resized = self.logo_image.copy()
            logo_resized.thumbnail((50, 50), Image.Resampling.LANCZOS)
            self.logo_tk = ImageTk.PhotoImage(logo_resized)
            tk.Label(login_frame, image=self.logo_tk, bg="#fffaf0").pack(pady=5)
        else:
            tk.Label(login_frame, text="🇵🇪", font=("Helvetica", 40, "bold"), bg="#fffaf0").pack(pady=5)
        
        tk.Label(login_frame, text="PERÚ CULTURAL", font=("Helvetica", 30, "bold"), bg="#fffaf0").pack(pady=10)
        tk.Label(login_frame, text="Descubre cuentos, textilería y sitios históricos por región", font=("Helvetica", 12), bg="#fffaf0").pack(pady=5)

        tk.Label(login_frame, text="Usuario:", bg="#fffaf0").pack(pady=(15, 5))
        self.entry_usuario = tk.Entry(login_frame, width=30)
        self.entry_usuario.pack()

        tk.Label(login_frame, text="Contraseña:", bg="#fffaf0").pack(pady=(15, 5))
        self.entry_contrasena = tk.Entry(login_frame, show="*", width=30)
        self.entry_contrasena.pack()

        tk.Button(login_frame, text="INGRESAR", bg="#d35400", fg="white", padx=20, pady=8, command=self.verificar_login).pack(pady=20)
        # Botón para registrarse
        tk.Button(login_frame, text="REGISTRARSE", bg="#2980b9", fg="white", padx=20, pady=8, command=self.mostrar_registro).pack(pady=6)
        # Ingresar con token
        tk.Button(login_frame, text="INGRESAR CON TOKEN", bg="#16a085", fg="white", padx=20, pady=8, command=self.mostrar_token_login).pack(pady=6)

    def verificar_login(self):
        u = self.entry_usuario.get()
        p = self.entry_contrasena.get()
        if u == self.usuario_correcto and p == self.contrasena_correcta:
            self.logged_in = True
            self.usuario = u
            self.mostrar_app_principal()
        else:
            # Intentar autenticar contra users.json si existe
            ruta_u = os.path.join(os.getcwd(), 'users.json')
            try:
                if os.path.exists(ruta_u):
                    with open(ruta_u, 'r', encoding='utf-8') as fu:
                        users = json.load(fu)
                else:
                    users = []
            except Exception:
                users = []

            aut = False
            for us in users:
                if us.get('username') == u:
                    salt = us.get('salt','')
                    h = us.get('hash','')
                    ph = hashlib.sha256((salt + p).encode('utf-8')).hexdigest()
                    if ph == h:
                        aut = True
                        break

            if aut:
                self.logged_in = True
                self.usuario = u
                self.mostrar_app_principal()
            else:
                messagebox.showerror("Acceso denegado", "Usuario o contraseña incorrectos.")

    def mostrar_registro(self):
        top = tk.Toplevel(self.root)
        top.title('Registro de usuario')
        top.geometry('420x320')

        tk.Label(top, text='Crear una cuenta', font=("Helvetica", 14, 'bold')).pack(pady=8)
        frm = tk.Frame(top, bg='#f7f3ee')
        frm.pack(fill='both', expand=True, padx=12, pady=8)

        tk.Label(frm, text='Usuario:', bg='#f7f3ee').grid(row=0, column=0, sticky='w', pady=6)
        e_user = tk.Entry(frm, width=30)
        e_user.grid(row=0, column=1, pady=6)

        tk.Label(frm, text='Contraseña:', bg='#f7f3ee').grid(row=1, column=0, sticky='w', pady=6)
        e_pass = tk.Entry(frm, show='*', width=30)
        e_pass.grid(row=1, column=1, pady=6)

        tk.Label(frm, text='Confirmar contraseña:', bg='#f7f3ee').grid(row=2, column=0, sticky='w', pady=6)
        e_pass2 = tk.Entry(frm, show='*', width=30)
        e_pass2.grid(row=2, column=1, pady=6)

        def on_registrar():
            u = e_user.get().strip()
            p = e_pass.get().strip()
            p2 = e_pass2.get().strip()
            if not u or not p:
                messagebox.showwarning('Registro', 'Usuario y contraseña requeridos')
                return
            if p != p2:
                messagebox.showwarning('Registro', 'Las contraseñas no coinciden')
                return

            ruta_u = os.path.join(os.getcwd(), 'users.json')
            try:
                if os.path.exists(ruta_u):
                    with open(ruta_u, 'r', encoding='utf-8') as fu:
                        users = json.load(fu)
                else:
                    users = []
            except Exception:
                users = []

            for us in users:
                if us.get('username') == u:
                    messagebox.showwarning('Registro', 'El usuario ya existe')
                    return

            salt = uuid.uuid4().hex
            h = hashlib.sha256((salt + p).encode('utf-8')).hexdigest()
            token = uuid.uuid4().hex
            users.append({'username': u, 'salt': salt, 'hash': h, 'token': token})
            try:
                with open(ruta_u, 'w', encoding='utf-8') as fu:
                    json.dump(users, fu, ensure_ascii=False, indent=2)
                messagebox.showinfo('Registro', f'Usuario creado. Guarda este token:\n{token}')
                top.destroy()
            except Exception as e:
                messagebox.showerror('Registro', str(e))

        tk.Button(frm, text='Registrar', bg='#27ae60', fg='white', command=on_registrar).grid(row=4, column=0, pady=12)
        tk.Button(frm, text='Cancelar', bg='#c0392b', fg='white', command=top.destroy).grid(row=4, column=1, pady=12)

    def mostrar_token_login(self):
        top = tk.Toplevel(self.root)
        top.title('Ingresar con token')
        top.geometry('420x200')
        tk.Label(top, text='Ingresa tu token', font=("Helvetica", 12)).pack(pady=8)
        e_token = tk.Entry(top, width=60)
        e_token.pack(pady=6)

        def usar_token():
            tok = e_token.get().strip()
            ruta_u = os.path.join(os.getcwd(), 'users.json')
            try:
                if os.path.exists(ruta_u):
                    with open(ruta_u, 'r', encoding='utf-8') as fu:
                        users = json.load(fu)
                else:
                    users = []
            except Exception:
                users = []

            for us in users:
                if us.get('token') == tok:
                    self.logged_in = True
                    self.usuario = us.get('username')
                    messagebox.showinfo('Token', f'Bienvenido {self.usuario}')
                    top.destroy()
                    self.mostrar_app_principal()
                    return
            messagebox.showerror('Token', 'Token inválido')

        tk.Button(top, text='Ingresar', bg='#2980b9', fg='white', command=usar_token).pack(pady=8)
        tk.Button(top, text='Cancelar', bg='#c0392b', fg='white', command=top.destroy).pack()

    def mostrar_app_principal(self):
        for w in self.root.winfo_children():
            w.destroy()

        # Panel lateral izquierdo (navegación)
        left_panel = tk.Frame(self.root, bg="#2c3e50", width=200)
        left_panel.pack(side="left", fill="y")
        left_panel.pack_propagate(False)

        # Logo/Título
        if self.logo_image:
            logo_resized = self.logo_image.copy()
            logo_resized.thumbnail((60, 60), Image.Resampling.LANCZOS)
            self.logo_tk_main = ImageTk.PhotoImage(logo_resized)
            tk.Label(left_panel, image=self.logo_tk_main, bg="#2c3e50").pack(pady=15)
        else:
            tk.Label(left_panel, text="🇵🇪", font=("Helvetica", 50, "bold"), bg="#2c3e50", fg="#ecf0f1").pack(pady=15)
        
        # Botones principales (mejorados)
        btn_inicio = tk.Button(left_panel, text="📍 Inicio", command=self.mostrar_inicio, bg="#e67e22", fg="white", font=("Helvetica", 11, "bold"), padx=15, pady=10, relief="raised", bd=2)
        btn_inicio.pack(pady=8, padx=10, fill="x")

        btn_regiones = tk.Button(left_panel, text="🗺️ Regiones", command=self.mostrar_regiones, bg="#e67e22", fg="white", font=("Helvetica", 11, "bold"), padx=15, pady=10, relief="raised", bd=2)
        btn_regiones.pack(pady=8, padx=10, fill="x")

        # Botón para compartir historias
        btn_compartir = tk.Button(left_panel, text="✍️ Comparte tu historia", command=self.mostrar_form_compartir, bg="#c0392b", fg="white", font=("Helvetica", 10, "bold"), padx=10, pady=8, relief="raised", bd=2)
        btn_compartir.pack(pady=8, padx=10, fill="x")

        # Botón para ver historias públicas
        btn_historias = tk.Button(left_panel, text="📚 Historias públicas", command=self.mostrar_historias_publicas, bg="#34495e", fg="white", font=("Helvetica", 10, "bold"), padx=10, pady=8, relief="raised", bd=2)
        btn_historias.pack(pady=8, padx=10, fill="x")

        # Selector de idiomas
        tk.Label(left_panel, text="🌐 Idiomas", bg="#2c3e50", fg="#ecf0f1", font=("Helvetica", 11, "bold")).pack(pady=(15, 5), padx=10, anchor="w")
        
        idioma_var = tk.StringVar(left_panel, value=self.idioma_actual)
        for idioma in IDIOMAS.keys():
            rb = tk.Radiobutton(left_panel, text=idioma, variable=idioma_var, value=idioma, command=lambda i=idioma: self.cambiar_idioma(i), bg="#2c3e50", fg="#ecf0f1", activebackground="#34495e", activeforeground="white")
            rb.pack(anchor="w", padx=20, pady=2)

        # Contenido principal
        self.content = tk.Frame(self.root, bg="#f7f3ee")
        self.content.pack(side="right", fill="both", expand=True)
        
        self.mostrar_inicio()

    def mostrar_inicio(self):
        for w in self.content.winfo_children():
            w.destroy()

        trad = IDIOMAS[self.idioma_actual]
        self.current_view = 'inicio'

        tk.Label(self.content, text=trad["bienvenida"], font=("Helvetica", 28, "bold"), bg="#f7f3ee").pack(pady=10)
        if getattr(self, 'logged_in', False) and getattr(self, 'usuario', None):
            tk.Label(self.content, text=f"Usuario: {self.usuario}", font=("Helvetica", 14, "italic"), bg="#f7f3ee").pack(pady=4)
        tk.Label(self.content, text=trad["desc_inicio"], font=("Helvetica", 12), bg="#f7f3ee").pack(pady=8)
        suger_frame = tk.Frame(self.content, bg="#f7f3ee")
        suger_frame.pack(pady=8)
        tk.Button(suger_frame, text="Explorar regiones", command=self.mostrar_regiones, bg="#2980b9", fg="white").pack(side="left", padx=6)
        tk.Button(suger_frame, text="Mis favoritos (sugerido)", command=self.mostrar_regiones, bg="#27ae60", fg="white").pack(side="left", padx=6)
        tk.Label(self.content, text="🇵🇪", font=("Helvetica", 120), bg="#f7f3ee").pack(pady=14)

    def cambiar_idioma(self, idioma):
        self.idioma_actual = idioma
        # Recargar la vista actual según el estado
        try:
            if self.current_view == 'inicio':
                self.mostrar_inicio()
            elif self.current_view == 'regiones':
                self.mostrar_regiones()
            elif self.current_view == 'region' and self.current_region:
                self.mostrar_panel_region(self.current_region)
            else:
                self.mostrar_inicio()
        except Exception:
            pass

    def mostrar_regiones(self):
        for w in self.content.winfo_children():
            w.destroy()

        trad = IDIOMAS[self.idioma_actual]
        
        main_frame = tk.Frame(self.content, bg="#f7f3ee")
        main_frame.pack(fill="both", expand=True)

        # Panel izquierdo: lista de regiones
        left_regions = tk.Frame(main_frame, bg="#ecf0f1", width=280)
        left_regions.pack(side="left", fill="y", padx=10, pady=10)
        left_regions.pack_propagate(False)

        tk.Label(left_regions, text=trad["regiones"], font=("Helvetica", 14, "bold"), bg="#ecf0f1").pack(pady=10)

        # Canvas con scroll para regiones
        canvas = tk.Canvas(left_regions, bg="#ecf0f1")
        scrollbar = tk.Scrollbar(left_regions, orient="vertical", command=canvas.yview)
        scrollable = tk.Frame(canvas, bg="#ecf0f1")
        scrollable.bind("<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all")))
        canvas.create_window((0, 0), window=scrollable, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)
        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        # Botones para cada región
        regions = sorted(REGIONES_DATA.keys())
        # Grid de dos columnas dentro del frame scrollable
        grid_frame = tk.Frame(scrollable, bg="#ecf0f1")
        grid_frame.pack(fill="both", expand=True)
        grid_frame.columnconfigure(0, weight=1)
        grid_frame.columnconfigure(1, weight=1)
        for i, r in enumerate(regions):
            data = REGIONES_DATA[r]
            btn = tk.Button(grid_frame, text=f"{data.get('emoji','')}  {r}", 
                           command=functools.partial(self.mostrar_panel_region, r),
                           bg="white", fg="#2c3e50", font=("Helvetica", 10), padx=8, pady=8,
                           relief="raised", bd=1, wraplength=260, justify="left")
            row = i // 2
            col = i % 2
            btn.grid(row=row, column=col, sticky="ew", padx=6, pady=6)

        # Panel derecho: detalle de región seleccionada
        self.right_panel = tk.Frame(main_frame, bg="#f7f3ee")
        self.right_panel.pack(side="right", fill="both", expand=True, padx=10, pady=10)

        tk.Label(self.right_panel, text="Selecciona una región", font=("Helvetica", 14), bg="#f7f3ee", fg="#7f8c8d").pack(pady=20)
        self.current_view = 'regiones'
        self.current_region = None

    def mostrar_panel_region(self, region):
        # Limpiar panel derecho
        for w in self.right_panel.winfo_children():
            w.destroy()

        data = REGIONES_DATA.get(region)
        if not data:
            return

        trad = IDIOMAS[self.idioma_actual]
        # Estado
        self.current_view = 'region'
        self.current_region = region

        # Canvas con scroll para contenido
        canvas = tk.Canvas(self.right_panel, bg="#f7f3ee")
        scrollbar = tk.Scrollbar(self.right_panel, orient="vertical", command=canvas.yview)
        frame = tk.Frame(canvas, bg="#f7f3ee")
        frame.bind("<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all")))
        canvas.create_window((0, 0), window=frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)
        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        # Encabezado
        tk.Label(frame, text=f"{data.get('emoji','')}  {region}", font=("Helvetica", 18, "bold"), bg="#f7f3ee").pack(pady=8)
        tk.Label(frame, text=data.get("descripcion",""), bg="#f7f3ee", wraplength=500, justify="left", font=("Helvetica", 10)).pack(pady=6, padx=10)

        # Botones de interacción (expandidos)
        btn_frame = tk.Frame(frame, bg="#f7f3ee")
        btn_frame.pack(fill="x", padx=10, pady=10)

        tk.Button(btn_frame, text=f"📖 {trad['cuentos_btn']}", command=functools.partial(self.mostrar_lista_cuentos, region), 
                 bg="#8e44ad", fg="white", font=("Helvetica", 10, "bold"), padx=10, pady=8).pack(side="left", padx=5)
        
        tk.Button(btn_frame, text=f"🗺️ {trad['mapa']}", command=functools.partial(self.abrir_mapa, f"{region}, Perú"), 
                 bg="#27ae60", fg="white", font=("Helvetica", 10, "bold"), padx=10, pady=8).pack(side="left", padx=5)

        tk.Button(btn_frame, text=f"💾 {trad['exportar']}", command=functools.partial(self.exportar_region_markdown, region), 
                 bg="#16a085", fg="white", font=("Helvetica", 10, "bold"), padx=10, pady=8).pack(side="left", padx=5)

        # Imagen (abre una búsqueda en imágenes si no hay URL directa)
        tk.Button(btn_frame, text="🖼️ Ver imágenes", command=functools.partial(self.abrir_imagenes, f"{region} Perú"), 
             bg="#2980b9", fg="white", font=("Helvetica", 10, "bold"), padx=10, pady=8).pack(side="left", padx=5)

        # Botón para ver videos informativos
        tk.Button(btn_frame, text="🎥 Ver videos", command=lambda reg=region: self.mostrar_videos_region(reg), 
             bg="#e74c3c", fg="white", font=("Helvetica", 10, "bold"), padx=10, pady=8).pack(side="left", padx=5)
        self._seccion_lista(frame, f"🏺 {trad['culturas']}", data.get("culturas", []), region)
        self._seccion_lista(frame, f"🧵 {trad['textilerias']}", data.get("textilerias", []), region)
        
        tk.Label(frame, text=f"📍 {trad['sitios']}", font=("Helvetica", 12, "bold"), bg="#f7f3ee").pack(anchor="w", padx=20, pady=(10,0))
        sitios = data.get("sitios", [])
        for sitio in sitios:
            srow = tk.Frame(frame, bg="#f7f3ee")
            srow.pack(fill="x", padx=40, pady=2)
            tk.Label(srow, text=f"• {sitio}", bg="#f7f3ee", font=("Helvetica", 9)).pack(side="left", anchor="w")
            tk.Button(srow, text="Ver mapa", command=functools.partial(self.abrir_mapa, f"{sitio}, {region}, Perú"), 
                     bg="#27ae60", fg="white", font=("Helvetica", 8)).pack(side="right", padx=2)

    def mostrar_detalle_region(self, event):
        # Compatibilidad con la antigua lista: intentar obtener nombre y delegar
        try:
            sel = self.lista.curselection()
            if not sel:
                return
            txt = self.lista.get(sel[0])
            region = txt.split("  ", 1)[-1].strip()
            self.mostrar_detalle_region_por_nombre(region)
        except Exception:
            return

    def _seccion_lista(self, parent, titulo, items, region=None):
        if not items:
            return
        tk.Label(parent, text=titulo, font=("Helvetica", 12, "bold"), bg="#f7f3ee").pack(anchor="w", padx=20, pady=(10,0))
        for it in items:
            row = tk.Frame(parent, bg="#f7f3ee")
            row.pack(fill="x", padx=40, pady=2)
            tk.Label(row, text=f"• {it}", bg="#f7f3ee", wraplength=640, justify="left").pack(side="left", anchor="w")
            tk.Button(row, text="Detalles", command=functools.partial(self.mostrar_detalle_item, it), bg="#34495e", fg="white", font=("Helvetica", 8)).pack(side="right", padx=4)
            # Botón para abrir Google Imágenes con contexto (item + región)
            query = it if not region else f"{it} {region}"
            tk.Button(row, text="Imágenes", command=functools.partial(self.abrir_imagenes, f"{query} Perú cultura textil"), bg="#2980b9", fg="white", font=("Helvetica", 8)).pack(side="right")

    def mostrar_imagenes_item(self, item):
        # Buscar imágenes en carpetas públicas: public/region_images/<item> y public/historias
        found = []
        # carpeta por ítem
        name_dir = item.replace(' ', '_')
        possible_dir = os.path.join(os.getcwd(), 'public', 'region_images', name_dir)
        if os.path.isdir(possible_dir):
            for f in os.listdir(possible_dir):
                if f.lower().endswith(('.png', '.jpg', '.jpeg', '.gif', '.bmp')):
                    found.append(os.path.join(possible_dir, f))

        # buscar en historias públicas imágenes que contengan el nombre del ítem
        hist_dir = os.path.join(os.getcwd(), 'public', 'historias')
        if os.path.isdir(hist_dir):
            for f in os.listdir(hist_dir):
                lf = f.lower()
                if lf.endswith(('.png', '.jpg', '.jpeg', '.gif', '.bmp')) and item.lower().replace(' ', '_') in lf:
                    found.append(os.path.join(hist_dir, f))

        if not found:
            messagebox.showinfo('Imágenes', 'No se encontraron imágenes relacionadas con: ' + item)
            return

        top = tk.Toplevel(self.root)
        top.title(f'Imágenes — {item}')
        top.geometry('760x520')

        canvas = tk.Canvas(top, bg='#ffffff')
        scrollbar = tk.Scrollbar(top, orient='vertical', command=canvas.yview)
        frame = tk.Frame(canvas, bg='#ffffff')
        frame.bind('<Configure>', lambda e: canvas.configure(scrollregion=canvas.bbox('all')))
        canvas.create_window((0, 0), window=frame, anchor='nw')
        canvas.configure(yscrollcommand=scrollbar.set)
        canvas.pack(side='left', fill='both', expand=True)
        scrollbar.pack(side='right', fill='y')

        for p in found:
            row = tk.Frame(frame, bg='#ffffff', pady=6)
            row.pack(fill='x', padx=10)
            lbl = tk.Label(row, text=os.path.basename(p), bg='#ffffff')
            lbl.pack(side='left')
            def abrir(r=p):
                try:
                    if os.name == 'nt':
                        os.startfile(r)
                    else:
                        webbrowser.open('file://' + r)
                except Exception:
                    webbrowser.open('file://' + r)
            tk.Button(row, text='Abrir', command=abrir, bg='#27ae60', fg='white').pack(side='right')

    def mostrar_detalle_item(self, item):
        # Muestra una ventana con una descripción generada del ítem (cultura, textilería o sitio)
        top = tk.Toplevel(self.root)
        top.title(f"Detalle — {item}")
        top.geometry("560x360")
        desc = f"Información sobre {item}:\n\nEste elemento forma parte del patrimonio cultural vinculado a la región seleccionada. Aquí puede añadirse una descripción más detallada, imágenes, enlaces y recomendaciones para visitar o aprender técnicas relacionadas."
        tk.Label(top, text=item, font=("Helvetica", 14, "bold")).pack(pady=8)
        txt = tk.Text(top, wrap="word")
        txt.insert("1.0", desc)
        txt.config(state="disabled")
        txt.pack(fill="both", expand=True, padx=10, pady=8)

    def abrir_imagenes(self, consulta):
        # Abre una búsqueda en Google Imágenes para la consulta
        try:
            q = consulta.replace(' ', '+')
            url = f"https://www.google.com/search?tbm=isch&q={q}"
            webbrowser.open(url)
        except Exception as e:
            messagebox.showerror("Error imágenes", str(e))

    def mostrar_form_compartir(self):
        for w in self.content.winfo_children():
            w.destroy()

        trad = IDIOMAS[self.idioma_actual]
        self.current_view = 'compartir'

        tk.Label(self.content, text="✍️ Comparte tu historia con la comunidad", font=("Helvetica", 16, "bold"), bg="#f7f3ee").pack(pady=12)

        # Canvas con scroll para el formulario
        canvas = tk.Canvas(self.content, bg="#f7f3ee", highlightthickness=0)
        scrollbar = tk.Scrollbar(self.content, orient="vertical", command=canvas.yview)
        form = tk.Frame(canvas, bg="#f7f3ee")
        form.bind("<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all")))
        canvas.create_window((0, 0), window=form, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)
        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        tk.Label(form, text="Nombre:", bg="#f7f3ee").grid(row=0, column=0, sticky="w", pady=6, padx=20)
        entry_nombre = tk.Entry(form, width=40)
        entry_nombre.grid(row=0, column=1, sticky="w", pady=6)

        tk.Label(form, text="Título:", bg="#f7f3ee").grid(row=1, column=0, sticky="w", pady=6, padx=20)
        entry_titulo = tk.Entry(form, width=40)
        entry_titulo.grid(row=1, column=1, sticky="w", pady=6)

        tk.Label(form, text="Región:", bg="#f7f3ee").grid(row=2, column=0, sticky="w", pady=6, padx=20)
        region_var = tk.StringVar(value="")
        region_combo = tk.OptionMenu(form, region_var, "", *sorted(REGIONES_DATA.keys()))
        region_combo.grid(row=2, column=1, sticky="w", pady=6)

        # Selector de emojis coloridos
        tk.Label(form, text="Elige un icono:", bg="#f7f3ee").grid(row=3, column=0, sticky="nw", pady=6, padx=20)
        emoji_var = tk.StringVar(value="✍️")
        palette_frame = tk.Frame(form, bg="#f7f3ee")
        palette_frame.grid(row=3, column=1, sticky="w", pady=6)

        emojis = [
            ("✍️", "#f39c12"), ("🌸", "#ff9fb1"), ("🌞", "#f1c40f"), ("🌊", "#1abc9c"),
            ("🦙", "#8e44ad"), ("🌿", "#2ecc71"), ("🔥", "#e74c3c"), ("🎶", "#3498db"),
            ("🛶", "#16a085"), ("🏔️", "#95a5a6")
        ]

        def seleccionar_emoji(e, color):
            emoji_var.set(e)
            preview.config(text=e, bg=color)

        for i, (e, color) in enumerate(emojis):
            b = tk.Button(palette_frame, text=e, bg=color, fg="white", width=3, height=1,
                          command=lambda ee=e, cc=color: seleccionar_emoji(ee, cc), font=("Helvetica", 12))
            b.grid(row=0, column=i, padx=3, pady=2)

        # Previsualización grande
        preview_frame = tk.Frame(form, bg="#f7f3ee")
        preview_frame.grid(row=4, column=0, columnspan=2, pady=8, padx=20)
        preview = tk.Label(preview_frame, text=emoji_var.get(), font=("Helvetica", 36), width=4, bg="#f39c12", fg="white")
        preview.pack()

        tk.Label(form, text="Tu historia:", bg="#f7f3ee").grid(row=5, column=0, sticky="nw", pady=6, padx=20)
        txt_historia = tk.Text(form, width=60, height=10, wrap="word")
        txt_historia.grid(row=5, column=1, pady=6, padx=10)

        # Selección de imágenes
        imagenes_seleccionadas = []
        lbl_imgs = tk.Label(form, text="Imágenes: 0 seleccionadas", bg="#f7f3ee")
        lbl_imgs.grid(row=6, column=1, sticky="w", pady=6, padx=10)

        def actualizar_preview():
            pass

        def agregar_imagenes():
            files = filedialog.askopenfilenames(title="Selecciona imágenes", filetypes=[("Imagenes", "*.png;*.jpg;*.jpeg;*.gif;*.bmp")])
            if files:
                for f in files:
                    if f not in imagenes_seleccionadas:
                        imagenes_seleccionadas.append(f)
                lbl_imgs.config(text=f"Imágenes: {len(imagenes_seleccionadas)} seleccionadas")

        tk.Button(form, text="Agregar imágenes", command=agregar_imagenes, bg="#2980b9", fg="white").grid(row=6, column=0, sticky="w", pady=6, padx=20)

        btns = tk.Frame(form, bg="#f7f3ee")
        btns.grid(row=7, column=0, columnspan=2, pady=12, padx=20)

        def on_guardar():
            nombre = entry_nombre.get().strip()
            titulo = entry_titulo.get().strip()
            region = region_var.get().strip()
            emot = emoji_var.get()
            texto = txt_historia.get("1.0", tk.END).strip()
            self.guardar_historia(nombre, titulo, emot, texto, imagenes_seleccionadas, None, region)
            messagebox.showinfo("Éxito", "Tu historia ha sido guardada correctamente.")
            self.mostrar_inicio()

        tk.Button(btns, text="Guardar historia", bg="#27ae60", fg="white", padx=12, pady=6, command=on_guardar).pack(side="left", padx=8)
        tk.Button(btns, text="Volver", bg="#34495e", fg="white", padx=12, pady=6, command=self.mostrar_inicio).pack(side="left", padx=8)

    def guardar_historia(self, nombre, titulo, emoji, texto, imagenes=None, window=None, region=None):
        if not nombre:
            messagebox.showwarning("Falta nombre", "Por favor ingresa tu nombre.")
            return
        if not texto:
            messagebox.showwarning("Falta historia", "Por favor escribe tu historia antes de guardar.")
            return

        ruta = os.path.join(os.getcwd(), "historias_compartidas.json")
        entrada = {
            "nombre": nombre,
            "autor": getattr(self, 'usuario', None),
            "titulo": titulo,
            "emoji": emoji,
            "texto": texto,
            "region": region,
            "imagenes": [],
            "fecha": datetime.utcnow().isoformat()
        }
        try:
            if os.path.exists(ruta):
                with open(ruta, "r", encoding="utf-8") as f:
                    datos = json.load(f)
            else:
                datos = []
        except Exception:
            datos = []

        # Copiar imágenes (si las hay) a carpeta pública
        if imagenes:
            public_dir = os.path.join(os.getcwd(), "public", "historias")
            os.makedirs(public_dir, exist_ok=True)
            for src in imagenes:
                try:
                    base = os.path.basename(src)
                    name = f"{datetime.utcnow().strftime('%Y%m%d%H%M%S%f')}_{base}"
                    dst = os.path.join(public_dir, name)
                    shutil.copy2(src, dst)
                    # guardar ruta relativa desde cwd
                    entrada["imagenes"].append(os.path.relpath(dst, os.getcwd()))
                except Exception:
                    continue

        datos.append(entrada)
        try:
            with open(ruta, "w", encoding="utf-8") as f:
                json.dump(datos, f, ensure_ascii=False, indent=2)
            messagebox.showinfo("Guardado", f"Tu historia ha sido guardada en {ruta}")
            if window:
                window.destroy()
        except Exception as e:
            messagebox.showerror("Error al guardar", str(e))

    def abrir_mapa(self, consulta):
        # Abrir Google Maps en el navegador con la consulta
        try:
            url = f"https://www.google.com/maps/search/{consulta.replace(' ', '+')}"
            webbrowser.open(url)
        except Exception as e:
            messagebox.showerror("Error mapa", str(e))

    def reproducir_texto(self, texto):
        if not texto:
            messagebox.showinfo("Escuchar", "No hay texto disponible para reproducir.")
            return
        if self.tts_engine:
            try:
                self.tts_engine.say(texto)
                self.tts_engine.runAndWait()
            except Exception:
                messagebox.showerror("TTS", "Error al reproducir audio con TTS.")
        else:
            messagebox.showinfo("TTS no disponible", "La reproducción por voz no está disponible en este equipo. Instala 'pyttsx3' para habilitarla.")

    def mostrar_cuento(self, region, index):
        data = REGIONES_DATA.get(region, {})
        cuentos = data.get('cuentos', [])
        if index < 0 or index >= len(cuentos):
            return
        cuento_text = cuentos[index] + "\n\n" + data.get('narracion', '')
        top = tk.Toplevel(self.root)
        top.title(f"Cuento — {region}")
        top.geometry("640x480")
        txt = tk.Text(top, wrap="word")
        txt.insert("1.0", cuento_text)
        txt.config(state="disabled")
        txt.pack(fill="both", expand=True)

    def get_cuento_text(self, region, index):
        data = REGIONES_DATA.get(region, {})
        titles = data.get('cuentos', [])
        full = data.get('cuentos_full', [])
        title = titles[index] if index < len(titles) else ""
        if full and index < len(full):
            return full[index]
        # Generar texto por defecto si no hay cuento completo
        narr = data.get('narracion', '')
        texto = f"{title}\n\n{narr}\n\n(Continuación: historia tradicional de {region} inspirada en el título.)"
        return texto

    def mostrar_lista_cuentos(self, region):
        data = REGIONES_DATA.get(region, {})
        titles = data.get('cuentos', [])
        trad = IDIOMAS[self.idioma_actual]
        
        top = tk.Toplevel(self.root)
        top.title(f"{trad['cuentos_btn']} — {region}")
        top.geometry("800x500")

        left = tk.Frame(top, width=260, bg="#ecf0f1")
        left.pack(side="left", fill="y", padx=8, pady=8)
        left.pack_propagate(False)
        
        tk.Label(left, text=f"{trad['cuentos_btn']}", font=("Helvetica", 14, "bold"), bg="#ecf0f1").pack(pady=6)
        lb = tk.Listbox(left, bg="white", font=("Helvetica", 10))
        lb.pack(fill="both", expand=True)
        for t in titles:
            lb.insert(tk.END, t)

        right = tk.Frame(top, bg="#f7f3ee")
        right.pack(side="right", fill="both", expand=True, padx=8, pady=8)
        txt = tk.Text(right, wrap="word", font=("Helvetica", 10))
        txt.pack(fill="both", expand=True)

        def on_select(evt):
            sel = lb.curselection()
            if not sel:
                return
            i = sel[0]
            contenido = self.get_cuento_text(region, i)
            txt.config(state="normal")
            txt.delete("1.0", tk.END)
            txt.insert("1.0", contenido)
            txt.config(state="disabled")

        lb.bind('<<ListboxSelect>>', on_select)

        btns = tk.Frame(left, bg="#ecf0f1")
        btns.pack(fill="x", pady=6)
        tk.Button(btns, text=trad['escuchar'], command=lambda: self.reproducir_texto(self.get_cuento_text(region, lb.curselection()[0]) if lb.curselection() else ""), 
                 bg="#8e44ad", fg="white", font=("Helvetica", 9)).pack(fill="x")

    def mostrar_videos_region(self, region):
        data = REGIONES_DATA.get(region, {})
        videos = data.get("videos", [])
        culturas = data.get("culturas", [])
        textilerias = data.get("textilerias", [])
        sitios = data.get("sitios", [])
        
        # Limpiar contenido previo
        for w in self.content.winfo_children():
            w.destroy()
        
        trad = IDIOMAS[self.idioma_actual]
        self.current_view = 'videos'
        self.current_region = region
        
        # Título principal
        tk.Label(self.content, text=f"🎥 Videos de {region}", font=("Helvetica", 16, "bold"), bg="#f7f3ee", fg="#2c3e50").pack(pady=8)
        
        if not videos:
            tk.Label(self.content, text="No hay videos disponibles para esta región.", font=("Helvetica", 11), bg="#f7f3ee", fg="#c0392b").pack(pady=20)
            tk.Button(self.content, text="← Volver a Regiones", command=self.mostrar_regiones, bg="#2980b9", fg="white", font=("Helvetica", 10, "bold")).pack(pady=10)
            return
        
        # Categorizar videos basado en culturas, textilerias y sitios
        videos_por_categoria = {
            "🏛️ Culturas": [],
            "🧵 Textilería y Arte Textil": [],
            "🏰 Sitios Históricos": []
        }
        
        # Asignar videos a categorías basado en coincidencias con culturas, textilerias y sitios
        for vid in videos:
            titulo = vid.get('titulo', '').lower()
            asignado = False
            
            # Verificar si coincide con culturas
            for cultura in culturas:
                if cultura.lower() in titulo:
                    videos_por_categoria["🏛️ Culturas"].append(vid)
                    asignado = True
                    break
            
            if not asignado:
                # Verificar si coincide con textilerias
                for textileria in textilerias:
                    if any(palabra in titulo for palabra in ['textil', 'tejido', 'telar', 'tela', 'bordado']) or textileria.lower() in titulo:
                        videos_por_categoria["🧵 Textilería y Arte Textil"].append(vid)
                        asignado = True
                        break
            
            if not asignado:
                # Verificar si coincide con sitios
                for sitio in sitios:
                    if sitio.lower() in titulo:
                        videos_por_categoria["🏰 Sitios Históricos"].append(vid)
                        asignado = True
                        break
            
            # Si no coincide con ninguno, agregar a Culturas por defecto
            if not asignado:
                videos_por_categoria["🏛️ Culturas"].append(vid)
        
        # Canvas con scroll para los videos
        canvas = tk.Canvas(self.content, bg="#f7f3ee", highlightthickness=0)
        scrollbar = tk.Scrollbar(self.content, orient="vertical", command=canvas.yview)
        videos_frame = tk.Frame(canvas, bg="#f7f3ee")
        videos_frame.bind("<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all")))
        canvas.create_window((0, 0), window=videos_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)
        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
        
        # Mostrar videos por categoría
        for categoria, videos_cat in videos_por_categoria.items():
            if videos_cat:
                # Encabezado de categoría
                cat_header = tk.Frame(videos_frame, bg="#34495e")
                cat_header.pack(fill="x", padx=12, pady=(12, 6))
                tk.Label(cat_header, text=categoria, font=("Helvetica", 12, "bold"), bg="#34495e", fg="#ecf0f1").pack(anchor="w", padx=8, pady=6)
                
                # Videos de la categoría
                for vid in videos_cat:
                    vid_container = tk.Frame(videos_frame, bg="#ffffff", relief="solid", bd=1)
                    vid_container.pack(fill="x", padx=12, pady=6)
                    
                    # Contenedor interno con padding
                    inner_frame = tk.Frame(vid_container, bg="#ffffff")
                    inner_frame.pack(fill="both", padx=10, pady=8)
                    
                    # Título del video (más compacto)
                    tk.Label(inner_frame, text=f"▶ {vid['titulo']}", font=("Helvetica", 11, "bold"), bg="#ffffff", fg="#2980b9", wraplength=400, justify="left").pack(anchor="w", pady=4)
                    
                    # Botones en una fila
                    btn_frame = tk.Frame(inner_frame, bg="#ffffff")
                    btn_frame.pack(fill="x", pady=6)
                    
                    video_id = vid.get('video_id', '')
                    if video_id:
                        tk.Button(btn_frame, text="▶ Ver en YouTube", command=lambda vid_id=video_id: webbrowser.open(f"https://www.youtube.com/watch?v={vid_id}"), bg="#e74c3c", fg="white", font=("Helvetica", 9, "bold"), padx=8, pady=4).pack(side="left", padx=4)
                        tk.Label(btn_frame, text=f"youtu.be/{video_id}", font=("Helvetica", 8), fg="#7f8c8d").pack(side="left", padx=6)
        
        # Frame inferior con botón de volver
        bottom_frame = tk.Frame(self.content, bg="#f7f3ee")
        bottom_frame.pack(fill="x", pady=10)
        tk.Button(bottom_frame, text="← Volver a Regiones", command=self.mostrar_regiones, bg="#2980b9", fg="white", font=("Helvetica", 10, "bold"), padx=12, pady=6).pack()

    def mostrar_detalle_region_por_nombre(self, region):
        data = REGIONES_DATA.get(region)
        if not data:
            messagebox.showerror("Error", "Región no encontrada")
            return
        
        trad = IDIOMAS[self.idioma_actual]
        top = tk.Toplevel(self.root)
        top.title(f"{region} — Perú Cultural")
        top.geometry("820x640")

        canvas = tk.Canvas(top, bg="#f7f3ee")
        scrollbar = tk.Scrollbar(top, orient="vertical", command=canvas.yview)
        frame = tk.Frame(canvas, bg="#f7f3ee")
        frame.bind("<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all")))
        canvas.create_window((0, 0), window=frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)
        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        tk.Label(frame, text=f"{data.get('emoji','')}  {region}", font=("Helvetica", 20, "bold"), bg="#f7f3ee").pack(pady=8)
        tk.Label(frame, text=data.get("descripcion",""), bg="#f7f3ee", wraplength=760, justify="left").pack(pady=6)

        tk.Button(frame, text=f"📖 {trad['ver_lista']}", bg="#8e44ad", fg="white", command=functools.partial(self.mostrar_lista_cuentos, region), 
                 font=("Helvetica", 10, "bold")).pack(pady=6)
        tk.Button(frame, text=f"📜 {trad['escuchar']}", bg="#8e44ad", fg="white", command=functools.partial(self.reproducir_texto, data.get('narracion','')), 
                 font=("Helvetica", 10, "bold")).pack(pady=6)

        self._seccion_lista(frame, f"🏺 {trad['culturas']}", data.get("culturas", []), region)
        self._seccion_lista(frame, f"🧵 {trad['textilerias']}", data.get("textilerias", []), region)

        tk.Label(frame, text=f"📍 {trad['sitios']}", font=("Helvetica", 12, "bold"), bg="#f7f3ee").pack(anchor="w", padx=20, pady=(10,0))
        sitios = data.get("sitios", [])
        for sitio in sitios:
            srow = tk.Frame(frame, bg="#f7f3ee")
            srow.pack(fill="x", padx=40, pady=2)
            tk.Label(srow, text=f"• {sitio}", bg="#f7f3ee").pack(side="left", anchor="w")
            tk.Button(srow, text=trad['mapa'], command=functools.partial(self.abrir_mapa, f"{sitio}, {region}, Perú"), 
                     bg="#27ae60", fg="white").pack(side="right")

        tk.Button(frame, text=f"💾 {trad['exportar']}", bg="#27ae60", fg="white", command=lambda r=region: self.exportar_region_markdown(r), 
                 font=("Helvetica", 10, "bold")).pack(pady=12)

    def exportar_region_dialogo(self):
        # Método auxiliar (puede estar vacío o servir para futuro)
        pass
    
    def exportar_region_markdown(self, region):
        trad = IDIOMAS[self.idioma_actual]
        data = REGIONES_DATA.get(region)
        if not data:
            messagebox.showerror("Error", "Datos de la región no encontrados.")
            return

        md = []
        md.append(f"# {region} {data.get('emoji','')}")
        label_desc = trad.get('desc_inicio', 'Descripción')
        md.append(f"\n**{label_desc}:** {data.get('descripcion','')}\n")

        md.append(f"## {trad['cuentos']}")
        for c in data.get('cuentos',[]):
            md.append(f"- {c}")

        md.append(f"\n## {trad['narracion']}")
        md.append(data.get('narracion',''))

        md.append(f"\n## {trad['culturas']}")
        for c in data.get('culturas',[]):
            md.append(f"- {c}")

        md.append(f"\n## {trad['textilerias']}")
        for t in data.get('textilerias',[]):
            md.append(f"- {t}")

        md.append(f"\n## {trad['sitios']}")
        for s in data.get('sitios',[]):
            md.append(f"- {s}")

        contenido = "\n\n".join(md)

        # Guardar archivo en directorio actual con nombre region.md
        nombre = f"{region.replace(' ','_')}.md"
        ruta = os.path.join(os.getcwd(), nombre)
        try:
            with open(ruta, "w", encoding="utf-8") as f:
                f.write(contenido)
            messagebox.showinfo("Exportado", f"Registro exportado a {ruta}")
        except Exception as e:
            messagebox.showerror("Error al exportar", str(e))

    def mostrar_historias_publicas(self):
        # Mostrar la vista de historias guardadas en 'historias_compartidas.json' con diseño en tarjetas mejorado
        for w in self.content.winfo_children():
            w.destroy()

        # Canvas principal con scroll
        canvas = tk.Canvas(self.content, bg="#ecf0f1", highlightthickness=0)
        scrollbar = tk.Scrollbar(self.content, orient="vertical", command=canvas.yview)
        scrollable_frame = tk.Frame(canvas, bg="#ecf0f1")
        scrollable_frame.bind("<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all")))
        canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)

        # Permita scroll con rueda del ratón
        def on_mousewheel(event):
            canvas.yview_scroll(int(-1*(event.delta/120)), "units")
        canvas.bind_all("<MouseWheel>", on_mousewheel)

        # Título
        title_frame = tk.Frame(scrollable_frame, bg="#ecf0f1")
        title_frame.pack(fill="x", padx=20, pady=15)
        tk.Label(title_frame, text="📖 Historias Públicas Compartidas", font=("Helvetica", 18, "bold"), bg="#ecf0f1").pack(anchor="w")

        # Obtener historias
        ruta = os.path.join(os.getcwd(), "historias_compartidas.json")
        historias = []
        if os.path.exists(ruta):
            try:
                with open(ruta, "r", encoding="utf-8") as f:
                    historias = json.load(f)
            except Exception:
                historias = []

        # Si no hay historias
        if not historias:
            empty_frame = tk.Frame(scrollable_frame, bg="#ecf0f1")
            empty_frame.pack(fill="both", expand=True, padx=20, pady=40)
            tk.Label(empty_frame, text="📭 No hay historias publicadas aún", font=("Helvetica", 14), bg="#ecf0f1", fg="#7f8c8d").pack(pady=20)
            canvas.pack(side="left", fill="both", expand=True)
            scrollbar.pack(side="right", fill="y")
            self.current_view = 'historias'
            return

        # Crear tarjeta para cada historia
        for idx, h in enumerate(historias):
            tarjeta = tk.Frame(scrollable_frame, bg="#ffffff", relief="solid", bd=1)
            tarjeta.pack(fill="x", padx=15, pady=10)

            # Fila superior: Emoji, Título y Región
            header = tk.Frame(tarjeta, bg="#f39c12")
            header.pack(fill="x", pady=0)

            header_left = tk.Frame(header, bg="#f39c12")
            header_left.pack(side="left", fill="x", expand=True, padx=10, pady=8)

            emoji = h.get('emoji', '📝')
            titulo = h.get('titulo', '(sin título)')
            region = h.get('region', 'Sin región')
            nombre_autor = h.get('nombre', 'Anónimo')
            fecha = h.get('fecha', '')

            tk.Label(header_left, text=f"{emoji}  {titulo}", font=("Helvetica", 13, "bold"), bg="#f39c12", fg="white").pack(anchor="w")
            tk.Label(header_left, text=f"📍 {region}  •  Por: {nombre_autor}", font=("Helvetica", 9), bg="#f39c12", fg="#ecf0f1").pack(anchor="w")

            # Botón eliminar en la esquina derecha del header
            if getattr(self, 'logged_in', False):
                def crear_borrar(idx_interno=idx):
                    def borrar_historia():
                        resp = messagebox.askyesno('Eliminar', '¿Confirma eliminar esta historia?')
                        if not resp:
                            return
                        current_user = getattr(self, 'usuario', '')
                        is_author = (h.get('autor') and h.get('autor') == current_user) or (h.get('nombre') and h.get('nombre') == current_user)
                        if not is_author and current_user != 'ADMIN':
                            pwd = simpledialog.askstring('Confirmar', 'Ingresa tu contraseña:', show='*')
                            if not pwd:
                                return
                            ruta_u = os.path.join(os.getcwd(), 'users.json')
                            users = []
                            try:
                                if os.path.exists(ruta_u):
                                    with open(ruta_u, 'r', encoding='utf-8') as fu:
                                        users = json.load(fu)
                            except Exception:
                                users = []
                            valid = False
                            for us in users:
                                if us.get('username') == current_user:
                                    salt = us.get('salt', '')
                                    hsh = us.get('hash', '')
                                    ph = hashlib.sha256((salt + pwd).encode('utf-8')).hexdigest()
                                    if ph == hsh:
                                        valid = True
                                    break
                            if not valid:
                                messagebox.showerror('Error', 'Contraseña incorrecta.')
                                return
                        # Eliminar archivos
                        for ip in historias[idx_interno].get('imagenes', []):
                            fullp = os.path.join(os.getcwd(), ip)
                            try:
                                if os.path.exists(fullp):
                                    os.remove(fullp)
                            except Exception:
                                pass
                        # Eliminar entrada
                        try:
                            del historias[idx_interno]
                            with open(ruta, 'w', encoding='utf-8') as f:
                                json.dump(historias, f, ensure_ascii=False, indent=2)
                            messagebox.showinfo('Eliminado', 'Historia removida')
                            self.mostrar_historias_publicas()
                        except Exception as e:
                            messagebox.showerror('Error', str(e))
                    return borrar_historia
                tk.Button(header, text="🗑️ Eliminar", command=crear_borrar(idx), bg="#c0392b", fg="white", font=("Helvetica", 9), relief="flat").pack(side="right", padx=8, pady=8)

            # Contenido: Texto
            content_frame = tk.Frame(tarjeta, bg="#ffffff")
            content_frame.pack(fill="both", expand=True, padx=12, pady=10)

            texto = h.get('texto', '')
            if len(texto) > 300:
                texto_preview = texto[:300] + "..."
            else:
                texto_preview = texto

            txt_label = tk.Label(content_frame, text=texto_preview, bg="#ffffff", font=("Helvetica", 10), wraplength=700, justify="left")
            txt_label.pack(anchor="w", fill="both")

            # Imágenes (Grid)
            imagenes = h.get('imagenes', [])
            if imagenes:
                imgs_label = tk.Label(content_frame, text="Imágenes:", bg="#ffffff", font=("Helvetica", 10, "bold"), fg="#2c3e50")
                imgs_label.pack(anchor="w", pady=(8, 4))

                imgs_container = tk.Frame(content_frame, bg="#ffffff")
                imgs_container.pack(fill="both", padx=0, pady=4)

                # Grid de miniaturas
                for img_idx, img_path in enumerate(imagenes):
                    full_path = os.path.join(os.getcwd(), img_path)
                    if os.path.exists(full_path):
                        img_cell = tk.Frame(imgs_container, bg="#ecf0f1", relief="solid", bd=1)
                        img_cell.grid(row=img_idx // 4, column=img_idx % 4, padx=4, pady=4)

                        # Intentar mostrar miniatura
                        if PIL_AVAILABLE:
                            try:
                                img = Image.open(full_path)
                                img.thumbnail((140, 100), Image.Resampling.LANCZOS)
                                img_tk = ImageTk.PhotoImage(img)
                                img_label = tk.Label(img_cell, image=img_tk, bg="#ecf0f1")
                                img_label.image = img_tk
                                img_label.pack()
                            except Exception:
                                tk.Label(img_cell, text=f"📷\n{os.path.basename(full_path)[:15]}", bg="#ecf0f1", font=("Helvetica", 8), width=14, height=5).pack()
                        else:
                            tk.Label(img_cell, text=f"📷\n{os.path.basename(full_path)[:15]}", bg="#ecf0f1", font=("Helvetica", 8), width=14, height=5).pack()

                        # Botón abrir
                        def abrir_img(ruta=full_path):
                            try:
                                if os.name == 'nt':
                                    os.startfile(ruta)
                                else:
                                    webbrowser.open('file://' + ruta)
                            except Exception:
                                webbrowser.open('file://' + ruta)

                        btn = tk.Button(img_cell, text="Abrir", command=abrir_img, bg="#27ae60", fg="white", font=("Helvetica", 8), relief="flat")
                        btn.pack(fill="x", padx=2, pady=(2, 0))

            # Pie de tarjeta: fecha
            footer = tk.Frame(tarjeta, bg="#ecf0f1")
            footer.pack(fill="x", padx=12, pady=(0, 8))
            tk.Label(footer, text=f"📅 {fecha}", bg="#ecf0f1", font=("Helvetica", 8), fg="#7f8c8d").pack(anchor="e")

        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        self.current_view = 'historias'


if __name__ == "__main__":
    root = tk.Tk()
    app = PeruCulturalApp(root)
    root.mainloop()
