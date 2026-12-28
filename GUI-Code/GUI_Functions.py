from pathlib import Path
import tkinter as tk
from tkinter import filedialog,messagebox,simpledialog
import json

parent_folder = Path(__file__).resolve().parent / "notes.json"
parent_folder.mkdir(exist_ok=True)

def open_folder():
    global parent_folder # Esto por que vamos a trabajar con loa variable que ya existe, no crear una

    selected = filedialog.askdirectory(initialdir=parent_folder) # Esto abre el buscador de archivos y devuelve la ruta elegida
    if not selected:    # Si se cancela no hay ruta y retun
        return          # termina la funcion 

    parent_folder = Path(selected)                                  # Devuelve el folder como objeto para trabajar
    names =sorted(item.name for item in parent_folder.iterdir())    # Sorted ordenara los nombre de lo que haya dentro del folder, iterdir() mira lo que hay dentro del folder, lo otro lo itera 
    content_folder = "\n".join(names[:20]) or "Empty"               # Ordena los nombre renglon por renglon, los primeros 20, si no va devolver carpeta vacia sin tilde por que no se ponerla
    messagebox.showinfo(parent_folder.name, content_folder)         # Muestra una ventana con el nombre de la carpeta como titulo, ES TEMPORAL

def new_folder():
    name = simpledialog.askstring("New Folder", "Folder name:")     # se explica solo
    if not name or not name.strip():                                # Sale si se cancela o se deja vacio
        return

    try:
        (parent_folder / name.strip()).mkdir() # Esto construye la nueva ruta, esto puede fallar

    except FileExistsError: # Maneja error de que ya existe el  file
        messagebox.showerror("Error", "Something with that name already exists.") # se explica solo

    except OSError: # Maneja errores del sistema, uno nunca sabe
        messagebox.showerror("Error", "Could not be created. Check the name.")  # Again


def new_note():
    title = simpledialog.askstring("New Note", "Title:")
    if not title or not title.strip(): # Misma logica de antes
        return

    ruta = parent_folder / f"{title.strip()}.txt" # Por ahora como text para probar
    if ruta.exists():
        messagebox.showerror("Error", "A note with that title already exists.")
        return

    text_note = simpledialog.askstring("New Note", " Content:") # Por ahora esta es la estrategia, POR AHORA
    if text_note is None:
        return

    try:
        ruta.write_text(text_note, encoding="utf-8") # Va guardar el contenido en una file de texto asegurando con el utf

    except OSError:
        messagebox.showinfo("Error", "Could not be saved. Check the title.") # Misma logica
