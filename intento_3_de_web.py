# -*- coding: utf-8 -*-
from flask import Flask, request, redirect, url_for, render_template_string, flash
from markupsafe import escape

app = Flask(__name__)
app.secret_key = 'clave_segura'

# Lista en memoria (ejemplo). En produccion usa base de datos.
contactos = []

BASE_TEMPLATE = '''
<!doctype html>
<html lang="es">
  <head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1, shrink-to-fit=no">
    <title>Embarazo a temprana edad - Informacion y soluciones</title>
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.2/dist/css/bootstrap.min.css" rel="stylesheet">
  </head>
  <body class="bg-light">
    <nav class="navbar navbar-expand-lg navbar-dark bg-primary">
      <div class="container">
        <a class="navbar-brand" href="{{ url_for('index') }}">EmbarazoTemprano</a>
        <button class="navbar-toggler" type="button" data-bs-toggle="collapse" data-bs-target="#nav" aria-controls="nav" aria-expanded="false">
          <span class="navbar-toggler-icon"></span>
        </button>
        <div class="collapse navbar-collapse" id="nav">
          <ul class="navbar-nav ms-auto">
            <li class="nav-item"><a class="nav-link" href="{{ url_for('index') }}">Inicio</a></li>
            <li class="nav-item"><a class="nav-link" href="{{ url_for('soluciones') }}">Soluciones</a></li>
            <li class="nav-item"><a class="nav-link" href="{{ url_for('recursos') }}">Recursos</a></li>
            <li class="nav-item"><a class="nav-link" href="{{ url_for('contacto') }}">Contacto</a></li>
          </ul>
        </div>
      </div>
    </nav>

    <div class="container my-5">
      {% with messages = get_flashed_messages() %}
        {% if messages %}
          <div class="alert alert-success">{{ messages[0] }}</div>
        {% endif %}
      {% endwith %}

      {{ body | safe }}

    </div>

    <footer class="bg-white border-top py-3 mt-5">
      <div class="container text-center small text-muted">
        Proyecto educativo - Si estas en riesgo consulta a un profesional de salud o a una linea de ayuda local.
      </div>
    </footer>

    <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.2/dist/js/bootstrap.bundle.min.js"></script>
  </body>
</html>
'''

INDEX_BODY = '''
<div class="row">
  <div class="col-md-8">
    <h1>Embarazo a temprana edad</h1>
    <p class="lead">Informacion clara, sin juicios, sobre causas, consecuencias y soluciones practicas para adolescentes, familias y comunidades.</p>

    <h3>Que es</h3>
    <p>El embarazo a temprana edad se refiere a embarazos que ocurren durante la adolescencia (usualmente menores de 20 anos). Es un fenomeno con causas multiples: falta de acceso a educacion sexual, barreras a anticoncepcion, presion social o violencia sexual.</p>

    <h3>Consecuencias</h3>
    <ul>
      <li>Riesgos para la salud materna e infantil.</li>
      <li>Interrupcion de la educacion y oportunidades laborales.</li>
      <li>Impacto emocional y social en la joven y su familia.</li>
    </ul>

    <h3>Actitud practica</h3>
    <p>No se trata de culpar, sino de ofrecer soluciones reales: educacion sexual integral, acceso a servicios de salud amigables para jovenes, apoyo psicologico y acompanamiento familiar y escolar.</p>

    <a class="btn btn-primary mt-3" href="{{ url_for('soluciones') }}">Ver soluciones recomendadas</a>
  </div>

  <div class="col-md-4">
    <div class="card mb-3">
      <div class="card-body">
        <h5 class="card-title">Estas embarazada o preocupada</h5>
        <p class="card-text">Busca atencion medica cuanto antes. Si es posible, acude a servicios de salud publica o una clinica juvenil que garantice confidencialidad.</p>
        <a href="{{ url_for('recursos') }}" class="btn btn-outline-primary btn-sm">Recursos locales</a>
      </div>
    </div>

    <div class="card">
      <div class="card-body">
        <h6 class="card-subtitle mb-2 text-muted">Datos rapidos</h6>
        <p class="mb-0">La prevencion y el acompanamiento reducen riesgos. Las soluciones combinan educacion, salud y apoyo social.</p>
      </div>
    </div>
  </div>
</div>
'''

SOLUCIONES_BODY = '''
<h2>Soluciones efectivas</h2>
<p>Estas estrategias han demostrado reducir el embarazo en adolescentes cuando se aplican juntas:</p>

<ol>
  <li><strong>Educacion sexual integral:</strong> programas en la escuela y comunidad que expliquen biologia, consentimiento, relaciones sanas y anticoncepcion.</li>
  <li><strong>Acceso a anticoncepcion:</strong> distribuir metodos anticonceptivos y ofrecer consejeria no moralizante en centros de salud.</li>
  <li><strong>Acompanamiento socioemocional:</strong> servicios de consejeria para jovenes y familias; prevencion de violencia sexual.</li>
  <li><strong>Apoyo a la continuidad educativa:</strong> politicas escolares que permitan la reinsercion de adolescentes embarazadas o madres jovenes.</li>
  <li><strong>Programas comunitarios y mentoria:</strong> empoderamiento, alternativas de ocio y formacion profesional.</li>
</ol>
'''

RECURSOS_BODY = '''
<h2>Recursos y lineas de ayuda (ejemplo)</h2>
<p>Las direcciones y numeros son ilustrativos; sustituye por los servicios locales de tu pais o ciudad.</p>
<ul>
  <li>Centro de Salud Juvenil: consulta en tu sistema publico de salud.</li>
  <li>Linea de apoyo emocional: 01-800-XXX-XXXX (ejemplo).</li>
  <li>Organizaciones que ofrecen anticoncepcion y consejeria.</li>
</ul>
'''

CONTACT_BODY = '''
<h2>Contacto</h2>
<p>Deja tu nombre, correo y un mensaje. En este ejemplo se guarda solo en memoria en el servidor.</p>
<form method="post" action="{{ url_for('contacto') }}">
  <div class="mb-3">
    <label class="form-label">Nombre (opcional)</label>
    <input class="form-control" name="nombre" maxlength="100">
  </div>
  <div class="mb-3">
    <label class="form-label">Correo electronico</label>
    <input class="form-control" name="email" type="email" required>
  </div>
  <div class="mb-3">
    <label class="form-label">Mensaje</label>
    <textarea class="form-control" name="mensaje" rows="4" required></textarea>
  </div>
  <button class="btn btn-success" type="submit">Enviar</button>
</form>

<hr>
<h5>Contactos recibidos</h5>
<ul>
  {% for c in contactos %}
    <li><strong>{{ c.email|e }}</strong> - {{ c.mensaje|e }} {% if c.nombre %} ({{ c.nombre|e }}){% endif %}</li>
  {% else %}
    <li class="text-muted">No hay contactos aun.</li>
  {% endfor %}
</ul>
'''

@app.route('/')
def index():
    return render_template_string(BASE_TEMPLATE, body=INDEX_BODY)

@app.route('/soluciones')
def soluciones():
    return render_template_string(BASE_TEMPLATE, body=SOLUCIONES_BODY)

@app.route('/recursos')
def recursos():
    return render_template_string(BASE_TEMPLATE, body=RECURSOS_BODY)

@app.route('/contacto', methods=['GET', 'POST'])
def contacto():
    if request.method == 'POST':
        nombre = escape(request.form.get('nombre', '').strip())
        email = escape(request.form.get('email', '').strip())
        mensaje = escape(request.form.get('mensaje', '').strip())
        if not email or not mensaje:
            flash('Completa los campos obligatorios.')
            return redirect(url_for('contacto'))
        contactos.insert(0, {'nombre': nombre, 'email': email, 'mensaje': mensaje})
        flash('Gracias - tu solicitud ha sido registrada (ejemplo).')
        return redirect(url_for('contacto'))

    return render_template_string(BASE_TEMPLATE, body=CONTACT_BODY, contactos=contactos)

if __name__ == '__main__':
    app.run(debug=True)

