import json
import os
from kivy.app import App
from kivy.core.window import Window

# Configuración de ventana para PC (Windows/Linux/macOS).
Window.size = (1280, 800)
Window.minimum_width = 900
Window.minimum_height = 600
from kivy.metrics import dp
from kivy.uix.screenmanager import ScreenManager, Screen, FadeTransition
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.scrollview import ScrollView
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.image import Image
from kivy.uix.progressbar import ProgressBar
from kivy.uix.textinput import TextInput
from kivy.uix.popup import Popup
from kivy.graphics import Color, RoundedRectangle

BG = (0.035, 0.035, 0.045, 1)
PANEL = (0.085, 0.085, 0.105, 1)
RED = (0.72, 0.055, 0.12, 1)
WHITE = (0.94, 0.94, 0.96, 1)
MUTED = (0.62, 0.62, 0.68, 1)

LEVELS = [
    ("Nivel 1", "Principiante", "Observación, memoria y lógica",
     ["Observación consciente", "Memoria visual", "Patrones y lógica"],
     ["Durante 30 segundos observa un lugar. Después escribe mentalmente cinco detalles que recuerdes.",
      "Memoriza cinco objetos en orden. Cúbrelos e intenta recordar la secuencia.",
      "Busca qué elemento continúa: 2, 4, 8, 16, __."],
     [("¿Qué habilidad ayuda a detectar detalles?", ["Observación", "Impulsividad", "Suerte"], 0),
      ("¿Qué número sigue: 2, 4, 8, 16?", ["18", "24", "32"], 2),
      ("¿Qué mejora la memoria?", ["Distraerse", "Practicar el recuerdo", "Adivinar"], 1)]),
    ("Nivel 2", "Básico", "Concentración y análisis",
     ["Atención sostenida", "Separar hechos y opiniones", "Análisis de problemas"],
     ["Lee un párrafo breve y resume su idea principal sin copiarlo.",
      "Ante una afirmación, separa lo que sabes de lo que supones.",
      "Divide un problema grande en tres pasos pequeños y ordenados."],
     [("¿Qué es un hecho?", ["Una suposición", "Algo verificable", "Un rumor"], 1),
      ("¿Qué conviene hacer primero?", ["Definir el problema", "Culpar a alguien", "Actuar sin pensar"], 0),
      ("Concentrarse significa...", ["Hacer todo a la vez", "Prestar atención a una tarea", "No descansar nunca"], 1)]),
    ("Nivel 3", "Intermedio", "Pensamiento estratégico",
     ["Planificación", "Anticipar consecuencias", "Tomar decisiones"],
     ["Elige una meta semanal y escribe tres pasos realistas para alcanzarla.",
      "Antes de decidir, anota dos posibles consecuencias de cada opción.",
      "Compara opciones usando ventajas, riesgos y tiempo disponible."],
     [("Una buena estrategia considera...", ["Solo el resultado inmediato", "Consecuencias y alternativas", "La opinión más popular"], 1),
      ("¿Qué ayuda a planificar?", ["Definir pasos", "Improvisar siempre", "Ignorar límites"], 0),
      ("Ante dos opciones, conviene...", ["Compararlas con criterios", "Elegir al azar", "No decidir jamás"], 0)]),
    ("Nivel 4", "Avanzado", "Inteligencia social y comunicación",
     ["Escucha activa", "Empatía", "Comunicación asertiva"],
     ["Resume lo que otra persona dijo antes de responder para comprobar que entendiste.",
      "Piensa qué información te falta antes de juzgar una situación.",
      "Expresa un desacuerdo con respeto, explicando razones y escuchando la otra postura."],
     [("Escuchar activamente implica...", ["Interrumpir", "Comprender antes de responder", "Preparar una burla"], 1),
      ("La empatía ayuda a...", ["Entender otras perspectivas", "Controlar a otros", "Ganar siempre"], 0),
      ("Ser asertivo es...", ["Imponer", "Callar siempre", "Expresarse con respeto"], 2)]),
    ("Nivel 5", "Experto", "Liderazgo y resolución de problemas",
     ["Organización de equipos", "Delegación justa", "Resolver conflictos"],
     ["Distribuye tareas según habilidades, tiempo y carga de cada integrante.",
      "Acuerda responsabilidades claras y revisiones razonables con el equipo.",
      "En un conflicto, escucha a las partes y busca una solución justa."],
     [("Un buen líder...", ["Da claridad y escucha", "Hace todo solo", "Ignora al equipo"], 0),
      ("Delegar bien significa...", ["Repartir sin explicar", "Asignar según capacidades y recursos", "Evitar responsabilidades"], 1),
      ("Para resolver un conflicto...", ["Escuchar y buscar acuerdos", "Humillar", "Difundir rumores"], 0)]),
    ("Nivel 6", "Élite", "Integración de habilidades",
     ["Análisis bajo presión", "Prioridades", "Evaluación de resultados"],
     ["Ante varias tareas, ordénalas por importancia, urgencia y esfuerzo.",
      "Haz una pausa breve, identifica los datos y elige un siguiente paso seguro.",
      "Al terminar un proyecto, revisa qué funcionó y qué cambiarías."],
     [("Priorizar consiste en...", ["Ordenar por criterios", "Hacer todo a la vez", "Elegir lo más fácil siempre"], 0),
      ("Bajo presión ayuda...", ["Pausar y analizar", "Actuar impulsivamente", "Ignorar datos"], 0),
      ("Evaluar resultados permite...", ["Aprender y ajustar", "Evitar mejorar", "Buscar culpables"], 0)]),
    ("Nivel 7", "Maestro", "Desafío final y criterio propio",
     ["Caso integral", "Decisión ética", "Plan personal"],
     ["Caso: un equipo tiene poco tiempo y tareas desiguales. Propón un reparto justo y un plan de comunicación.",
      "Explica cómo protegerías la confianza y el consentimiento al influir en una decisión grupal.",
      "Diseña un plan de 30 días para seguir desarrollando tus habilidades."],
     [("La influencia responsable respeta...", ["La autonomía y el consentimiento", "El engaño", "La presión"], 0),
      ("Un plan sólido incluye...", ["Metas y revisiones", "Promesas vagas", "Castigos"], 0),
      ("El criterio propio requiere...", ["Pensar y revisar evidencias", "Obedecer sin pensar", "Ignorar opiniones"], 0)])
]

def make_label(text, size=15, color=WHITE, height=None, bold=False, halign="left"):
    lbl = Label(text=text, font_size=sp(size), color=color, size_hint_y=None,
                height=dp(height) if height else None, halign=halign, valign="middle",
                bold=bold)
    lbl.bind(size=lambda inst, val: setattr(inst, "text_size", (val[0], None)))
    return lbl

def sp(value):
    return dp(value)

class YButton(Button):
    def __init__(self, **kwargs):
        kwargs.setdefault("background_normal", "")
        kwargs.setdefault("background_down", "")
        kwargs.setdefault("background_color", RED)
        kwargs.setdefault("color", WHITE)
        kwargs.setdefault("font_size", sp(15))
        kwargs.setdefault("size_hint_y", None)
        kwargs.setdefault("height", dp(48))
        super().__init__(**kwargs)

class Panel(BoxLayout):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        with self.canvas.before:
            Color(*PANEL)
            self.rect = RoundedRectangle(radius=[dp(14)])
        self.bind(pos=self._update, size=self._update)
    def _update(self, *args):
        self.rect.pos = self.pos
        self.rect.size = self.size

class BaseScreen(Screen):
    def shell(self, title="PROYECTO YAGAMI"):
        root = BoxLayout(orientation="vertical", padding=dp(16), spacing=dp(12))
        header = BoxLayout(size_hint_y=None, height=dp(48), spacing=dp(8))
        back = YButton(text="‹", size_hint_x=None, width=dp(48))
        back.bind(on_release=lambda *_: self.go("home"))
        header.add_widget(back)
        header.add_widget(make_label(title, 17, WHITE, bold=True))
        root.add_widget(header)
        return root
    def go(self, name):
        self.manager.current = name

class HomeScreen(BaseScreen):
    def on_pre_enter(self, *args):
        self.clear_widgets()
        root = BoxLayout(orientation="vertical", padding=dp(16), spacing=dp(12))
        root.add_widget(make_label("PROYECTO YAGAMI", 25, WHITE, 42, True, "center"))
        root.add_widget(make_label("DISCIPLINA  •  INTELIGENCIA  •  ESTRATEGIA", 10, MUTED, 24, False, "center"))
        cover = Image(source=os.path.join(os.path.dirname(__file__), "assets", "cover.png"),
                      size_hint_y=0.52, allow_stretch=True, keep_ratio=True)
        root.add_widget(cover)
        app = App.get_running_app()
        done = len(app.progress.get("completed", []))
        total = sum(len(x[4]) for x in LEVELS)
        root.add_widget(make_label(f"Tu progreso: {done}/{total} misiones completadas", 14, WHITE, 30, True))
        bar = ProgressBar(max=total, value=done, size_hint_y=None, height=dp(10))
        root.add_widget(bar)
        for txt, target in [("ENTRENAR", "levels"), ("MI PROGRESO", "stats"), ("ACERCA DEL PROYECTO", "about")]:
            b = YButton(text=txt)
            b.bind(on_release=lambda _, t=target: self.go(t))
            root.add_widget(b)
        root.add_widget(make_label("Entrena tu criterio. Respeta la autonomía de los demás.", 11, MUTED, 30, False, "center"))
        self.add_widget(root)

class LevelsScreen(BaseScreen):
    def on_pre_enter(self, *args):
        self.clear_widgets()
        root = self.shell("RUTA DE ENTRENAMIENTO")
        scroll = ScrollView()
        listing = BoxLayout(orientation="vertical", spacing=dp(10), size_hint_y=None)
        listing.bind(minimum_height=listing.setter("height"))
        app = App.get_running_app()
        for i, level in enumerate(LEVELS):
            unlocked = (i == 0 or f"level_{i-1}" in app.progress.get("passed", []))
            card = Panel(orientation="vertical", padding=dp(12), spacing=dp(5), size_hint_y=None, height=dp(116))
            title = f"{level[0]}  |  {level[1]}" if unlocked else f"🔒 {level[0]}  |  Bloqueado"
            card.add_widget(make_label(title, 16, WHITE, 28, True))
            card.add_widget(make_label(level[2], 12, MUTED, 26))
            button = YButton(text="ABRIR NIVEL" if unlocked else "COMPLETA EL NIVEL ANTERIOR",
                             disabled=not unlocked, height=dp(38))
            button.bind(on_release=lambda _, idx=i: self.open_level(idx))
            card.add_widget(button)
            listing.add_widget(card)
        scroll.add_widget(listing)
        root.add_widget(scroll)
        self.add_widget(root)
    def open_level(self, idx):
        self.manager.get_screen("level").level_index = idx
        self.go("level")

class LevelScreen(BaseScreen):
    level_index = 0
    def on_pre_enter(self, *args):
        self.clear_widgets()
        level = LEVELS[self.level_index]
        root = self.shell(f"{level[0].upper()} • {level[1].upper()}")
        root.add_widget(make_label(level[2], 14, MUTED, 32))
        scroll = ScrollView()
        content = BoxLayout(orientation="vertical", spacing=dp(10), size_hint_y=None)
        content.bind(minimum_height=content.setter("height"))
        app = App.get_running_app()
        for i, (topic, exercise) in enumerate(zip(level[3], level[4])):
            key = f"{self.level_index}_{i}"
            completed = key in app.progress.get("completed", [])
            panel = Panel(orientation="vertical", padding=dp(12), spacing=dp(7), size_hint_y=None, height=dp(150))
            panel.add_widget(make_label(("✓ " if completed else "") + topic, 15, WHITE, 28, True))
            panel.add_widget(make_label(exercise, 12, MUTED, 65))
            btn = YButton(text="REVISAR MISIÓN" if completed else "INICIAR MISIÓN", height=dp(38))
            btn.bind(on_release=lambda _, li=self.level_index, mi=i: self.open_mission(li, mi))
            panel.add_widget(btn)
            content.add_widget(panel)
        scroll.add_widget(content)
        root.add_widget(scroll)
        quiz = YButton(text="EVALUACIÓN DEL NIVEL")
        quiz.bind(on_release=lambda *_: self.start_quiz())
        root.add_widget(quiz)
        self.add_widget(root)
    def open_mission(self, li, mi):
        screen = self.manager.get_screen("mission")
        screen.level_index, screen.mission_index = li, mi
        self.go("mission")
    def start_quiz(self):
        screen = self.manager.get_screen("quiz")
        screen.level_index = self.level_index
        screen.question_index = 0
        screen.score = 0
        self.go("quiz")

class MissionScreen(BaseScreen):
    level_index = 0
    mission_index = 0
    def on_pre_enter(self, *args):
        self.clear_widgets()
        level = LEVELS[self.level_index]
        root = self.shell("MISIÓN")
        root.add_widget(make_label(level[3][self.mission_index], 21, WHITE, 45, True))
        root.add_widget(make_label(level[4][self.mission_index], 16, MUTED, 110))
        root.add_widget(make_label("Cuando termines, marca la misión como completada. Puedes escribir tus reflexiones en tu cuaderno.", 13, WHITE, 70))
        notes = TextInput(hint_text="Mis observaciones o aprendizajes...", multiline=True,
                          background_color=PANEL, foreground_color=WHITE, hint_text_color=MUTED,
                          cursor_color=RED, padding=dp(12))
        root.add_widget(notes)
        btn = YButton(text="MARCAR COMO COMPLETADA")
        btn.bind(on_release=lambda *_: self.complete())
        root.add_widget(btn)
        self.add_widget(root)
    def complete(self):
        app = App.get_running_app()
        key = f"{self.level_index}_{self.mission_index}"
        if key not in app.progress["completed"]:
            app.progress["completed"].append(key)
            app.save_progress()
        self.go("level")

class QuizScreen(BaseScreen):
    level_index = 0
    question_index = 0
    score = 0
    def on_pre_enter(self, *args):
        self.render_question()
    def render_question(self):
        self.clear_widgets()
        level = LEVELS[self.level_index]
        root = self.shell("EVALUACIÓN")
        questions = level[5]
        if self.question_index >= len(questions):
            self.finish(root)
            return
        q, options, correct = questions[self.question_index]
        root.add_widget(make_label(f"PREGUNTA {self.question_index+1} DE {len(questions)}", 12, MUTED, 28, True))
        root.add_widget(make_label(q, 19, WHITE, 90, True))
        for idx, option in enumerate(options):
            btn = YButton(text=option, height=dp(52))
            btn.bind(on_release=lambda _, choice=idx: self.answer(choice))
            root.add_widget(btn)
        root.add_widget(make_label(f"Aciertos: {self.score}", 12, MUTED, 28))
        self.add_widget(root)
    def answer(self, choice):
        question = LEVELS[self.level_index][5][self.question_index]
        if choice == question[2]:
            self.score += 1
        self.question_index += 1
        self.render_question()
    def finish(self, root):
        passed = self.score >= 2
        root.add_widget(make_label(f"RESULTADO: {self.score}/3", 25, WHITE, 60, True, "center"))
        root.add_widget(make_label("¡Nivel superado!" if passed else "Aún no superado. Repasa las misiones e inténtalo otra vez.", 15, MUTED, 70, False, "center"))
        if passed:
            app = App.get_running_app()
            key = f"level_{self.level_index}"
            if key not in app.progress["passed"]:
                app.progress["passed"].append(key)
                app.save_progress()
        btn = YButton(text="VOLVER AL NIVEL")
        btn.bind(on_release=lambda *_: self.go("level"))
        root.add_widget(btn)

class StatsScreen(BaseScreen):
    def on_pre_enter(self, *args):
        self.clear_widgets()
        root = self.shell("MI PROGRESO")
        app = App.get_running_app()
        root.add_widget(make_label(f"Misiones completadas: {len(app.progress['completed'])}", 18, WHITE, 42, True))
        root.add_widget(make_label(f"Niveles superados: {len(app.progress['passed'])}/7", 18, WHITE, 42, True))
        root.add_widget(make_label("Sigue practicando con constancia. El progreso se guarda en este dispositivo.", 14, MUTED, 80))
        reset = YButton(text="REINICIAR PROGRESO", background_color=(0.35, 0.08, 0.10, 1))
        reset.bind(on_release=self.confirm_reset)
        root.add_widget(reset)
        self.add_widget(root)
    def confirm_reset(self, *_):
        content = BoxLayout(orientation="vertical", padding=dp(12), spacing=dp(10))
        content.add_widget(make_label("¿Seguro que quieres borrar tu progreso?", 14, WHITE, 55))
        row = BoxLayout(spacing=dp(8), size_hint_y=None, height=dp(45))
        popup = Popup(title="Confirmar", content=content, size_hint=(.85, .3))
        yes = YButton(text="SÍ")
        no = YButton(text="CANCELAR")
        yes.bind(on_release=lambda *_: self.reset(popup))
        no.bind(on_release=popup.dismiss)
        row.add_widget(yes); row.add_widget(no); content.add_widget(row)
        popup.open()
    def reset(self, popup):
        app = App.get_running_app()
        app.progress = {"completed": [], "passed": []}
        app.save_progress()
        popup.dismiss()
        self.on_pre_enter()

class AboutScreen(BaseScreen):
    def on_pre_enter(self, *args):
        self.clear_widgets()
        root = self.shell("ACERCA DEL PROYECTO")
        root.add_widget(make_label("Proyecto Yagami es un programa de práctica personal para fortalecer habilidades útiles: atención, memoria, razonamiento, planificación, comunicación y liderazgo.", 16, WHITE, 150))
        root.add_widget(make_label("No es una prueba clínica ni mide tu inteligencia. Avanza a tu ritmo, descansa y usa tus habilidades con respeto. La influencia responsable nunca requiere engaño, presión o control.", 14, MUTED, 150))
        self.add_widget(root)

class YagamiApp(App):
    def build(self):
        self.title = "Proyecto Yagami"
        Window.clearcolor = BG
        self.progress = self.load_progress()
        sm = ScreenManager(transition=FadeTransition())
        for name, cls in [("home", HomeScreen), ("levels", LevelsScreen), ("level", LevelScreen),
                          ("mission", MissionScreen), ("quiz", QuizScreen), ("stats", StatsScreen),
                          ("about", AboutScreen)]:
            sm.add_widget(cls(name=name))
        return sm
    def load_progress(self):
        path = os.path.join(self.user_data_dir, "progress.json")
        try:
            with open(path, "r", encoding="utf-8") as f:
                data = json.load(f)
                return {"completed": data.get("completed", []), "passed": data.get("passed", [])}
        except Exception:
            return {"completed": [], "passed": []}
    def save_progress(self):
        os.makedirs(self.user_data_dir, exist_ok=True)
        path = os.path.join(self.user_data_dir, "progress.json")
        with open(path, "w", encoding="utf-8") as f:
            json.dump(self.progress, f, ensure_ascii=False, indent=2)

if __name__ == "__main__":
    YagamiApp().run()