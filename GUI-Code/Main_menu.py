import tkinter as tk
from tkinter import font as tkfont
import GUI_Functions as gf

# --- VARIABLES DE CONFIGURACION VISUAL ---

BG = "#120900"      # Background color: Color de fondo de la ventana.
FG = "#ffb000"      # Foreground color: Color principal de elementos visuales.
DIM = "#8a5a00"     # Color atenuado: Color secundario
ROW_HEIGHT = 34     # Alto de cada opción en píxeles
MARGIN = 24         # Margen o espaciado horizontal

# --- OPCIONES DEL MENU DE INICIO ---

# La idea es centralizar los textos y acciones del menú para no tener que
# buscarlos por todo el código de la interfaz.

OPTIONS = [
    ("New Note", "Create", "Write a new note", gf.new_note),                    # Estas funciones son prototipos
    ("New Folder", "Create", "Make a new folder", gf.new_folder),               # Prototipo
    ("Open Folders", "Browse", "See your existing folders", gf.open_folder),    # Prototipo
]

selection = 0 # Leccion de opciones, empieza en 0 para sumar y restar, la idea es usar las teclas.
letters = 0   # El numero de letras que se dibujaran por tick, para el efecto de que se van escribiendo.
ticks = 0     # Contador que representa numero de ejecuciones de animacion.

# Estructura de cada tupla en OPTIONS:
#   +----------+--------------------+------------------------------+
#   | Posición | Contenido          | Función                      |
#   +----------+--------------------+------------------------------+
#   | [0]      | "New Note"         | Nombre de la opción          |
#   | [1]      | "Create"           | Categoría                    |
#   | [2]      | "Write a new note" | Texto de ayuda               |
#   | [3]      | None               | Callback / función a ejecutar|
#   +----------+--------------------+------------------------------+

# --- VENTANA PRINCIPAL ---
root = tk.Tk()
root.title("Main menu")
root.geometry("800x500")
root.minsize(520, 360)

# --- CANVAS ---
canvas = tk.Canvas(root, bg = BG, highlightthickness = 0) # Crea el canvas en root, sin highligh y con el color de fondo.
canvas.pack(fill = "both",expand = True) # Coloca el canvas vertical y horizontalmente, y permite que se expanda con la ventana.

# --- SELECCION DE TIPOGRAFIAS ---
available_fonts = tkfont.families()                            # Entrega todas las fonts de la computadora
preferred_fonts = ("VT323", "Fixedsys Excelsior", "Monocraft") # Fuentes que comprobar en sistema

font_family = "Courier" # Por si ninguna fuente esta en el pc de user (Courier siempre esta es iconico)

for font in preferred_fonts:    # Itera sobre preferred_fonts
    if font in available_fonts: # Chequea si la iteracion esta en las disponibles
        font_family = font      # Define la font a usar como la que si esta disponible
        break

FONT = (font_family, 14) # Define la fuente, con tupla se puede en tkinter, primer argumento font y segundo tamano

# --- FUNCIONES GUI ---

# Funcion de dibujar el texto
def draw_text(x, y, content, color = FG, anchor = "w"): # Mejor una funcion a usar creat_text para usar la funcion en otras funciones
    canvas.create_text(x, y, text = content, fill = color,
                       font = FONT, anchor = anchor)

# Funcion de dibujar todo
def draw():
    canvas.delete("all") # Esto elimina el dibujo para redibujarlo luego, estrategia de redibujado completo.

    w, h = canvas.winfo_width(), canvas.winfo_height() # Esto va definir w y h como la anchura y altura actual
                                                       # de la ventana, asi si el usuario la mueve se actualiza solo todo.

    # --- Marco principal y lineas divisoras ---
    canvas.create_rectangle(10 , 10 , w - 10 , h - 10 , outline = FG, width = 3)
        # Esto crea un rectangulo a 10 pixeles del contorno de la ventana
        # define el color de este rectangulo como el FG y el grosor del mismo como el numero que quiera
    canvas.create_line(10, 54, w - 10, 54, fill=FG, width=2) # Dibuja la linea de arriba
    canvas.create_line(10, h - 84, w - 10, h - 84, fill=FG, width=2) # Dibuja la linea de abajo

    # --- Encabezado ---
    draw_text(MARGIN, 32, "NOTES SYSTEM v0.1")
    draw_text(w - MARGIN, 32, "MAIN MENU", anchor="e")

    # --- Opciones + Resaltado de las mismas ---
    for i, (name, category, _, _) in enumerate(OPTIONS):  # Recorre cada opción con su índice (i) y desempaqueta solo nombre y categoría
        y = 90 + i * ROW_HEIGHT                          # Calcula la coordenada Y centrada de la fila (empieza en 90 px)
        color = FG                                       # Color por defecto del texto (ámbar principal)

        if i == selection:                               # Si esta fila es la que tiene el cursor/selección activa:
            canvas.create_rectangle(                     # Dibuja una barra sólida detrás de la opción
                18, y - ROW_HEIGHT / 2,                  # Esquina superior izquierda (margen 18, borde superior de la fila)
                w - 18, y + ROW_HEIGHT / 2,              # Esquina inferior derecha (ancho menos margen 18, borde inferior)
                fill=FG, outline=""                      # Relleno ámbar sin borde para efecto "bloque iluminado"
            )
            color = BG                                   # Invierte el texto a oscuro para que contraste sobre el bloque FG

        draw_text(MARGIN, y, name, color)                # Dibuja el nombre alineado a la izquierda (margen MARGIN)
        draw_text(w - MARGIN, y, category, color, anchor="e")  # Dibuja la categoría alineada a la derecha ("e" = este/east)

    # --- Panel de abajo: Descripcion y el efecto de ticks
    cursor = "█" if (ticks // 16) % 2 == 0 else " "        # Alterna bloque sólido y espacio cada 16 ticks para parpadear
    help_text = OPTIONS[selection][2]                      # Obtiene el texto de ayuda [2] de la opción activa
    draw_text(MARGIN, h - 58, "> " + help_text[:letters] + cursor)  # Dibuja el prompt revelando solo `letters` caracteres + cursor
    draw_text(MARGIN, h - 30, "UP/DOWN select    ENTER confirm    ESC quit", DIM)  # Barra inferior de atajos en color atenuado

    # Esto solo dibuja las lineas para ese efecto de monitor viejo #LARP
    for y in range(0, h, 4):                                # Recorre la altura de 0 a h en saltos de 4 px
        canvas.create_line(0, y, w, y, fill=BG)             # Dibuja la linea horizontal del mismo color del fondo

# Funcion de control de seleccion
def select_option(i):             # i es el indice de las teclas o raton se define abajo
    global selection, letters     # Modifica el estado global del menú y la animación
    i = i % len(OPTIONS)          # El indice es el residuo de dividirlo entre cuantas opciones hay, lo que hace que vuelva a 0 si se pasa
    if i != selection:            # Solo actualiza si realmente cambió la fila activa
        selection, letters = i, 0 # Guarda la nueva selección y reinicia el typewriter
        draw()                    # Redibuja el canvas con el nuevo resaltado

# Funcion de ejecutar la opcion seleccionada
def confirm_option(event=None):       # Acepta event opcional para funcionar con .bind() y llamadas directas
    action = OPTIONS[selection][3]    # Obtiene el callback (índice 3) de la opción activa
    if action:                        # Evita TypeError si la opción aún no tiene función, por que estoy haciendo la interfaz aun, en realidad no sirve ni mierda nada de esto
        action()                      # Ejecuta la acción asociada a la fila seleccionada

# Control de mouse
def row_at(y):                                          # Convierte la coordenada vertical (y) del ratón en un índice de OPTIONS
    i = int((y - (90 - ROW_HEIGHT / 2)) // ROW_HEIGHT)  # Desplaza al borde superior de la fila 0 y divide entre el alto de fila
    return i if 0 <= i < len(OPTIONS) else None         # Devuelve el índice válido o None si está fuera del menú

# Funcion de seleccion y control con mouse
def on_mouse_move(event):     # Se ejecuta al mover el cursor sobre el canvas
    i = row_at(event.y)       # Obtiene la fila bajo el puntero
    if i is not None:         # Evita llamar a select_option() si el ratón está en un espacio vacío
        select_option(i)      # Resalta la opción sobre la que está el cursor

# Funcion que hace que funcione el click
def on_click(event):                  # Maneja el clic izquierdo sobre el canvas
    if row_at(event.y) is not None:   # Comprueba que el clic cayó encima de una opción válida
        on_mouse_move(event)          # Sincroniza la selección con la fila clicada
        confirm_option()              # Ejecuta la acción de esa opción

# Creo que es muy obvio que hace por el nombre
def animate():                  # Bucle periódico para parpadeo de cursor, typewriter y redibujado
    global letters, ticks       # Modifica los contadores globales de animación
    ticks += 1                  # Avanza un tick para el parpadeo del bloque cursor
    letters += 1                # Revela un carácter adicional del texto de ayuda
    draw()                      # Redibuja todo el canvas con el estado actualizado
    root.after(30, animate)     # Programa la siguiente ejecución de animate() en 30 ms

# Cosas de las malditas teclas y el mouse
root.bind("<Up>", lambda e: select_option(selection - 1))    # Flecha arriba: mueve la selección a la fila anterior
root.bind("<Down>", lambda e: select_option(selection + 1))  # Flecha abajo: mueve la selección a la fila siguiente
root.bind("<Return>", confirm_option)                        # Enter: confirma y ejecuta la opción seleccionada
root.bind("<Escape>", lambda e: root.destroy())              # Esc: cierra la ventana y termina la app
canvas.bind("<Motion>", on_mouse_move)                       # Conecta el movimiento del ratón al hover del menú
canvas.bind("<Button-1>", on_click)                          # Conecta el clic izquierdo a seleccionar y confirmar

animate()        # Arranca el bucle de animación antes de entrar a la ventana
root.mainloop()  # Inicia el ciclo de eventos de Tkinter (mantiene la app viva)