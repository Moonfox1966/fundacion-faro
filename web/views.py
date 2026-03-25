from django.shortcuts import render


def inicio(request):
    noticias_destacadas = [
        {
            "categoria": "Fundación",
            "titulo": "Fundación Faro inicia su etapa de diseño institucional",
            "resumen": "Avanzamos en la definición de identidad, modelo formativo y hoja de ruta del proyecto."
        },
        {
            "categoria": "Programa Piloto",
            "titulo": "Puerto Montt será el punto de partida",
            "resumen": "El piloto comenzará en la Región de Los Lagos con proyección regional."
        },
        {
            "categoria": "Modelo Formativo",
            "titulo": "Una propuesta que une STEM y humanidades aplicadas",
            "resumen": "La fundación impulsará una formación desafiante, integral y con propósito."
        }
    ]

    contexto = {
        "titulo_hero": "Impulsamos el talento que puede transformar el futuro",
        "subtitulo_hero": (
            "Fundación Faro para el Desarrollo del Talento nace para identificar, "
            "formar y acompañar a estudiantes con altas capacidades, ofreciéndoles "
            "una experiencia educativa desafiante, humana y diferenciada."
        ),
        "noticias_destacadas": noticias_destacadas,
    }
    return render(request, "web/inicio.html", contexto)


def quienes_somos(request):
    contexto = {
        "proposito": (
            "Promover el desarrollo del talento y ampliar oportunidades para "
            "estudiantes con altas capacidades."
        ),
        "vision": (
            "Ser una referencia en Chile en identificación, formación y "
            "proyección del talento joven."
        ),
        "mision": (
            "Identificar y acompañar estudiantes con altas capacidades mediante "
            "experiencias formativas avanzadas, integrales y significativas."
        ),
        "valores": [
            "Excelencia",
            "Equidad de oportunidades",
            "Curiosidad",
            "Rigor",
            "Humanidad",
            "Compromiso",
        ],
    }
    return render(request, "web/quienes_somos.html", contexto)


def programa_piloto(request):
    contexto = {
        "ciudad_inicio": "Puerto Montt",
        "alcance_inicial": "Regional",
        "nivel_inicio": "1° medio",
        "enfoque_formativo": "STEM + humanidades aplicadas",
        "modalidad": "Por definir",
        "cupos_estimados": "Por definir",
    }
    return render(request, "web/programa_piloto.html", contexto)


def noticias(request):
    lista_noticias = [
        {
            "categoria": "Fundación",
            "titulo": "Fundación Faro avanza en su diseño institucional",
            "resumen": "Continúa el trabajo de definición estratégica y formativa."
        },
        {
            "categoria": "Alianzas",
            "titulo": "Se exploran vínculos para fortalecer el proyecto",
            "resumen": "La fundación busca colaboración con actores educativos y territoriales."
        },
        {
            "categoria": "Convocatorias",
            "titulo": "Próximamente se informarán las primeras etapas del piloto",
            "resumen": "Las novedades serán publicadas oportunamente en el sitio."
        }
    ]
    return render(request, "web/noticias.html", {"noticias": lista_noticias})


def preguntas_frecuentes(request):
    preguntas = [
        {
            "pregunta": "¿Qué son las altas capacidades?",
            "respuesta": (
                "Son habilidades y potencialidades que pueden expresarse en "
                "razonamiento, creatividad, aprendizaje profundo u otras áreas."
            ),
        },
        {
            "pregunta": "¿Quiénes podrán participar del piloto?",
            "respuesta": (
                "Inicialmente, estudiantes de 1° medio, en el marco del piloto "
                "con base en Puerto Montt."
            ),
        },
        {
            "pregunta": "¿La fundación trabajará solo en Puerto Montt?",
            "respuesta": (
                "Puerto Montt será el punto de partida, con proyección regional."
            ),
        },
        {
            "pregunta": "¿Cómo se podrá tomar contacto?",
            "respuesta": (
                "A través del formulario del sitio y los canales institucionales."
            ),
        },
    ]
    return render(request, "web/preguntas_frecuentes.html", {"preguntas": preguntas})


def contacto(request):
    contexto = {
        "correo": "contacto@fundacionfaro.cl",
        "ubicacion": "Puerto Montt, Región de Los Lagos",
    }
    return render(request, "web/contacto.html", contexto)