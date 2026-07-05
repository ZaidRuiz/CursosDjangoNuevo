from django.shortcuts import render, HttpResponse

# Menú adaptado con las nuevas rutas para el proyecto 'cursos'
menu = """
    <nav>
        <a href="/">Bienvenida</a> | 
        <a href="/cursos/">Lista de Cursos</a> | 
        <a href="/contacto/">Contacto</a>
    </nav>
    <hr>
"""

# 1. Vista principal (bienvenida)
def bienvenida(request):
    contenido = """
    <h1>Bienvenid@ a la Plataforma de Cursos</h1>
    <p>Aprende con nosotros :) .</p>
    """
    return HttpResponse(menu + contenido)

# 2. Cursos (Lista de cursos)
def lista_cursos(request):
    contenido = """
    <h2>Nuestros Cursos Disponibles</h2>
    <ul>
        <li><strong>Curso:</strong> 1.</li>
        <li><strong>Curso:</strong> 2.</li>
        <li><strong>Curso:</strong> 3.</li>
    </ul>
    """
    return HttpResponse(menu + contenido)

# 3. Contacto (formulario)
def contacto(request):
    contenido = """
    <h2>Formulario de Contacto</h2>
    <form>
        <p>Nombre: <input type="text" name="nombre"></p>
        <p>Matrícula: <input type="text" name="matricula"></p>
        <p>Mensaje:</p>
        <p><textarea cols="50" rows="6" name="mensaje"></textarea></p>
        <p><input type="submit" value="Enviar Datos"></p>
    </form>
    """
    return HttpResponse(menu + contenido)