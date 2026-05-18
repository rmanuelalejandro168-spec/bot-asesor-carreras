from __future__ import annotations

import asyncio

asyncio.set_event_loop_policy(
    asyncio.WindowsSelectorEventLoopPolicy()
)

from typing import Any, Dict, List, Optional, Text

from rasa_sdk import Action, Tracker
from rasa_sdk.events import (
    EventType,
    SlotSet,
    Restarted,
)
from rasa_sdk.executor import CollectingDispatcher
from rasa_sdk.forms import FormValidationAction
from rasa_sdk.types import DomainDict


# =========================================================
# BASE DE DATOS DE CARRERAS
# =========================================================

CAREERS = {

    # =====================================================
    # STEM
    # =====================================================

    "stem_programacion_abstracto": {
        "careers": [
            "Ciencia de Datos",
            "Inteligencia Artificial",
            "Ingeniería en Software"
        ],

        "description":
            "Tienes un perfil lógico, analítico y orientado a tecnología avanzada. "
            "Disfrutas resolver problemas complejos y trabajar con sistemas inteligentes.",

        "universities": [
            "UNAM",
            "IPN",
            "TEC de Monterrey"
        ],

        "areas": [
            "IA",
            "Machine Learning",
            "Backend",
            "Big Data"
        ]
    },

    "stem_programacion_aplicado": {
        "careers": [
            "Ingeniería Informática",
            "Desarrollo de Software",
            "Ciberseguridad"
        ],

        "description":
            "Te gusta crear soluciones reales mediante tecnología y programación. "
            "Prefieres proyectos prácticos y desarrollo aplicado.",

        "universities": [
            "IPN",
            "UDG",
            "TEC de Monterrey"
        ],

        "areas": [
            "Apps",
            "Web",
            "Cloud",
            "Seguridad"
        ]
    },

    "stem_matematicas_abstracto": {
        "careers": [
            "Matemáticas Aplicadas",
            "Actuaría",
            "Ciencia de Datos"
        ],

        "description":
            "Posees una gran afinidad por el razonamiento matemático y la abstracción.",

        "universities": [
            "UNAM",
            "IPN",
            "CINVESTAV"
        ],

        "areas": [
            "Finanzas",
            "Investigación",
            "Estadística"
        ]
    },

    "stem_matematicas_aplicado": {
        "careers": [
            "Ingeniería Civil",
            "Ingeniería Industrial",
            "Ingeniería Mecánica"
        ],

        "description":
            "Te gusta aplicar matemáticas a problemas reales y proyectos tangibles.",

        "universities": [
            "IPN",
            "UDG",
            "TEC"
        ],

        "areas": [
            "Construcción",
            "Manufactura",
            "Procesos"
        ]
    },

    "stem_construccion_fisica_aplicado": {
        "careers": [
            "Mecatrónica",
            "Robótica",
            "Ingeniería Mecánica"
        ],

        "description":
            "Disfrutas construir, diseñar y trabajar con sistemas físicos y tecnología.",

        "universities": [
            "IPN",
            "TEC",
            "UDG"
        ],

        "areas": [
            "Automatización",
            "Robótica",
            "Industria"
        ]
    },

    "stem_construccion_fisica_abstracto": {
        "careers": [
            "Ingeniería Mecatrónica",
            "Ingeniería Electrónica",
            "Automatización"
        ],

        "description":
            "Te interesa comprender cómo funcionan los sistemas físicos y tecnológicos "
            "desde un enfoque más teórico y técnico.",

        "universities": [
            "IPN",
            "TEC",
            "UNAM"
        ],

        "areas": [
            "Electrónica",
            "Control",
            "Automatización"
        ]
    },

    # =====================================================
    # HUMANIDADES
    # =====================================================

    "humanidades_social": {
        "careers": [
            "Psicología",
            "Trabajo Social",
            "Recursos Humanos"
        ],

        "description":
            "Tienes facilidad para conectar con personas y comprender emociones.",

        "universities": [
            "UNAM",
            "UDG",
            "ITESO"
        ],

        "areas": [
            "Terapia",
            "Organizaciones",
            "Educación"
        ]
    },

    "humanidades_creativo": {
        "careers": [
            "Comunicación",
            "Diseño",
            "Marketing"
        ],

        "description":
            "Tu perfil creativo e innovador destaca en áreas de expresión e ideas.",

        "universities": [
            "ITESO",
            "TEC",
            "UDG"
        ],

        "areas": [
            "Publicidad",
            "Contenido",
            "Branding"
        ]
    },

    "humanidades_analitico": {
        "careers": [
            "Derecho",
            "Ciencias Políticas",
            "Economía"
        ],

        "description":
            "Disfrutas analizar situaciones, argumentar y comprender sistemas sociales.",

        "universities": [
            "UNAM",
            "ITAM",
            "UDG"
        ],

        "areas": [
            "Gobierno",
            "Consultoría",
            "Litigio"
        ]
    },

    # =====================================================
    # SALUD
    # =====================================================

    "salud_social": {
        "careers": [
            "Medicina",
            "Enfermería",
            "Nutrición"
        ],

        "description":
            "Tu interés principal está en ayudar personas y mejorar su bienestar.",

        "universities": [
            "UNAM",
            "UDG",
            "UANL"
        ],

        "areas": [
            "Hospitales",
            "Clínicas",
            "Salud pública"
        ]
    },

    "salud_analitico": {
        "careers": [
            "Química Clínica",
            "Biotecnología",
            "Farmacología"
        ],

        "description":
            "Combinas interés por la salud con pensamiento analítico y científico.",

        "universities": [
            "UNAM",
            "IPN",
            "UDG"
        ],

        "areas": [
            "Laboratorios",
            "Investigación",
            "Biotecnología"
        ]
    },

    "salud_creativo": {
        "careers": [
            "Nutrición",
            "Fisioterapia",
            "Terapia Ocupacional"
        ],

        "description":
            "Te interesa ayudar personas usando creatividad y soluciones prácticas.",

        "universities": [
            "UDG",
            "UANL",
            "ITESO"
        ],

        "areas": [
            "Rehabilitación",
            "Bienestar",
            "Salud integral"
        ]
    }
}


# =========================================================
# FUNCIÓN PRINCIPAL
# =========================================================

def get_recommendation(
    macro: Optional[str],
    tipo: Optional[str],
    stem_pref: Optional[str],
    stem_style: Optional[str],
):

    # ================= STEM =================

    if macro == "stem":

        key = f"stem_{stem_pref}_{stem_style}"

        return CAREERS.get(key)

    # ================= HUMANIDADES =================

    if macro == "humanidades":

        key = f"humanidades_{tipo}"

        return CAREERS.get(key)

    # ================= SALUD =================

    if macro == "salud":

        key = f"salud_{tipo}"

        return CAREERS.get(key)

    return None


# =========================================================
# VALIDACIÓN FORMULARIO
# =========================================================

class ValidateFormularioVocacional(FormValidationAction):

    def name(self) -> Text:
        return "validate_formulario_vocacional"

    async def required_slots(
        self,
        domain_slots: List[Text],
        dispatcher: CollectingDispatcher,
        tracker: Tracker,
        domain: DomainDict,
    ) -> List[Text]:

        slots = [
            "macro_area",
            "tipo_actividad",
            "estilo_colaboracion",
            "motivacion_principal",
            "entorno_laboral"
        ]

        if tracker.get_slot("macro_area") == "stem":

            slots.extend([
                "stem_preferencia",
                "stem_estilo_trabajo"
            ])

        return slots


# =========================================================
# ACCIÓN PRINCIPAL
# =========================================================

class ActionRecommendCareer(Action):

    def name(self) -> Text:
        return "action_recommend_career"

    def run(
        self,
        dispatcher: CollectingDispatcher,
        tracker: Tracker,
        domain: Dict[str, Any],
    ) -> List[EventType]:

        macro = tracker.get_slot("macro_area")
        tipo = tracker.get_slot("tipo_actividad")
        stem_pref = tracker.get_slot("stem_preferencia")
        stem_style = tracker.get_slot("stem_estilo_trabajo")

        estilo_colaboracion = tracker.get_slot("estilo_colaboracion")
        motivacion = tracker.get_slot("motivacion_principal")
        entorno = tracker.get_slot("entorno_laboral")

        result = get_recommendation(
            macro,
            tipo,
            stem_pref,
            stem_style
        )

        if not result:

            dispatcher.utter_message(
                text=
                "🤔 No pude generar una recomendación exacta.\n\n"
                "Te recomiendo repetir el cuestionario para analizar mejor tu perfil."
            )

            return []

        careers = "\n".join(
            [f"• {career}" for career in result["careers"]]
        )

        universities = "\n".join(
            [f"🏛️ {u}" for u in result["universities"]]
        )

        areas = "\n".join(
            [f"🔹 {a}" for a in result["areas"]]
        )

        # =====================================================
        # PERFIL EXTRA
        # =====================================================

        perfil_extra = []

        if estilo_colaboracion == "equipo":
            perfil_extra.append(
                "🤝 Tienes afinidad por trabajos colaborativos y dinámicos."
            )

        if estilo_colaboracion == "individual":
            perfil_extra.append(
                "🧠 Trabajas bien de manera autónoma y concentrada."
            )

        if motivacion == "dinero":
            perfil_extra.append(
                "💰 Te motivan las oportunidades de crecimiento económico."
            )

        if motivacion == "impacto":
            perfil_extra.append(
                "🌎 Buscas generar impacto positivo en otras personas."
            )

        if motivacion == "creatividad":
            perfil_extra.append(
                "🎨 La creatividad y la innovación son importantes para ti."
            )

        if entorno == "oficina":
            perfil_extra.append(
                "💻 Prefieres ambientes organizados y tecnológicos."
            )

        if entorno == "dinamico":
            perfil_extra.append(
                "🚀 Disfrutas ambientes activos y variados."
            )

        perfil_extra_text = "\n".join(perfil_extra)

        # =====================================================
        # MENSAJE FINAL
        # =====================================================

        message = f"""
🎯 PERFIL VOCACIONAL DETECTADO

{result['description']}

{perfil_extra_text}

💼 Carreras recomendadas:

{careers}

🏫 Universidades sugeridas:

{universities}

🚀 Áreas donde podrías trabajar:

{areas}

💡 Consejo:
Investiga planes de estudio, mira experiencias de estudiantes y explora proyectos reales relacionados con estas carreras.
"""

        dispatcher.utter_message(text=message)

        return [
            SlotSet(
                "carrera_recomendada",
                result["careers"][0]
            )
        ]


# =========================================================
# REINICIAR TEST
# =========================================================

class ActionRestart(Action):

    def name(self) -> Text:
        return "action_restart"

    def run(
        self,
        dispatcher: CollectingDispatcher,
        tracker: Tracker,
        domain: Dict[str, Any],
    ) -> List[EventType]:

        dispatcher.utter_message(
            text=
            "🔄 Reiniciando el test vocacional...\n\n"
            "Escribe:\n"
            "👉 quiero orientación vocacional"
        )

        return [Restarted()]