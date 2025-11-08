from flask import Flask, render_template_string, url_for

app = Flask(__name__)

# ------------------------------
# Template base
# ------------------------------
base_html = """
<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{{ title }}</title>
<style>
    body { margin:0; font-family:'Arial',sans-serif; background: radial-gradient(ellipse at bottom, #0b0c10 0%, #000000 100%); color:#c5c6c7; }
    .stars { position:fixed; width:100%; height:100%; background:transparent; z-index:-1; overflow:hidden; }
    .star { position:absolute; background:white; border-radius:50%; opacity:0.8; animation:twinkle 5s infinite; }
    @keyframes twinkle { 0%,100%{opacity:0.8;} 50%{opacity:0.2;} }
    header { background-color:rgba(31,40,51,0.9); padding:20px; text-align:center; position:sticky; top:0; z-index:100; }
    header h1 { margin:0; color:#66fcf1; text-shadow:0 0 10px #66fcf1; }
    nav { margin-top:10px; }
    nav a { color:#c5c6c7; text-decoration:none; margin:0 15px; font-weight:bold; transition:0.3s; }
    nav a:hover { color:#66fcf1; text-shadow:0 0 5px #66fcf1; }
    .container { padding:20px; max-width:1200px; margin:auto; }
    .section { margin-bottom:60px; }
    .section h2 { color:#45a29e; text-align:center; margin-bottom:20px; text-shadow:0 0 5px #45a29e; }
    .images { display:flex; flex-wrap:wrap; justify-content:center; gap:20px; }
    .planet { width:100%; max-width:300px; border-radius:15px; transition:transform 0.5s, box-shadow 0.5s; cursor:pointer; }
    .planet:hover { transform: translateY(-10px) rotate(-2deg); box-shadow:0 0 20px #66fcf1; }
    .planet-description { text-align:center; margin-top:10px; color:#c5c6c7; }
    footer { background-color:rgba(31,40,51,0.9); text-align:center; padding:20px; color:#c5c6c7; text-shadow:0 0 5px #c5c6c7; }
    .back { margin-top:20px; text-align:center; }
    .back a { color:#66fcf1; text-decoration:none; font-weight:bold; }
</style>
</head>
<body>
<div class="stars" id="stars"></div>
<header>
    <h1>Explorando o Espaço</h1>
    <nav>
        <a href="{{ url_for('home') }}">Home</a>
        <a href="{{ url_for('planetas') }}">Planetas</a>
        <a href="{{ url_for('galaxias') }}">Galáxias</a>
        <a href="{{ url_for('nebulosas') }}">Nebulosas</a>
    </nav>
</header>
<div class="container">
    {{ content|safe }}
</div>
<footer>
    &copy; 2025 Exploração do Espaço | Feito com Flask
</footer>
<script>
const starsContainer = document.getElementById('stars');
for(let i=0;i<150;i++){
    const star=document.createElement('div');
    star.classList.add('star');
    const size=Math.random()*3+1;
    star.style.width=size+'px';
    star.style.height=size+'px';
    star.style.top=Math.random()*100+'%';
    star.style.left=Math.random()*100+'%';
    star.style.animationDuration=Math.random()*5+2+'s';
    starsContainer.appendChild(star);
}
</script>
</body>
</html>
"""

# ------------------------------
# Dados dos planetas
# ------------------------------
planetas_info = {
    "mercurio": {
        "nome": "Mercúrio",
        "img": "https://upload.wikimedia.org/wikipedia/commons/4/4a/Mercury_in_true_color.jpg",
        "resumo": "O menor planeta do Sistema Solar e o mais próximo do Sol, com grandes diferenças de temperatura e superfície cheia de crateras."
    },
    "venus": {
        "nome": "Vênus",
        "img": "https://upload.wikimedia.org/wikipedia/commons/8/85/Venus_globe.jpg",
        "resumo": "Atmosfera densa cheia de dióxido de carbono, efeito estufa extremo, a 'irmã' da Terra em tamanho, mas ambiente inóspito."
    },
    "terra": {
        "nome": "Terra",
        "img": "https://upload.wikimedia.org/wikipedia/commons/9/97/The_Earth_seen_from_Apollo_17.jpg",
        "resumo": "Nosso planeta natal, único conhecido por abrigar vida, com vasta água líquida e atmosfera rica em oxigênio."
    },
    "marte": {
        "nome": "Marte",
        "img": "https://upload.wikimedia.org/wikipedia/commons/c/c7/Mars_23_aug_2003_hubble.jpg",
        "resumo": "O planeta vermelho, com calotas polares, montanhas e sinais de água no passado; alvo de muitas missões robóticas."
    },
    "jupiter": {
        "nome": "Júpiter",
        "img": "https://upload.wikimedia.org/wikipedia/commons/e/e2/Jupiter.jpg",
        "resumo": "O gigante gasoso do Sistema Solar, com a famosa Grande Mancha Vermelha e dezenas de luas; domina por massa o sistema externo."
    },
    "saturno": {
        "nome": "Saturno",
        "img": "https://upload.wikimedia.org/wikipedia/commons/c/c7/Saturn_during_Equinox.jpg",
        "resumo": "Conhecido pelos seus anéis amplos e brilhantes; outro gigante gasoso, com atmosfera densa e dezenas de luas fascinantes."
    },
    "urano": {
        "nome": "Urano",
        "img": "https://upload.wikimedia.org/wikipedia/commons/3/3d/Uranus2.jpg",
        "resumo": "O gigante ‘inclinadíssimo’, gira de lado, com atmosfera de metano e uma coloração azul-esverdeada suave."
    },
    "netuno": {
        "nome": "Netuno",
        "img": "https://upload.wikimedia.org/wikipedia/commons/5/56/Neptune_Full.jpg",
        "resumo": "Planeta azul afastado, com ventos muito fortes e atmosfera de hidrogênio/hélio misturados com metano que dão sua cor azul-esverdeada."
    }
}

# ------------------------------
# Rotas
# ------------------------------
@app.route('/')
def home():
    content = render_template_string("""
    <div class="section">
    <h2>Planetas do Sistema Solar</h2>
    <div class="images">
        {% for key, p in planetas.items() %}
        <div>
            <a href="{{ url_for('planeta', nome=key) }}">
                <img class="planet" src="{{ p.img }}" alt="{{ p.nome }}">
            </a>
            <div class="planet-description"><strong>{{ p.nome }}</strong></div>
        </div>
        {% endfor %}
    </div>
    </div>
    """, planetas=planetas_info)
    return render_template_string(base_html, title="Explorando o Espaço", content=content)

@app.route('/planetas')
def planetas():
    return home()

@app.route('/planeta/<nome>')
def planeta(nome):
    if nome.lower() in planetas_info:
        p = planetas_info[nome.lower()]
        content = f"""
        <div class="section">
            <h2>{p['nome']}</h2>
            <img class="planet" src="{p['img']}" alt="{p['nome']}">
            <div class="planet-description">{p['resumo']}</div>
            <div class="back"><a href="{{{{ url_for('planetas') }}}}">⬅ Voltar à lista de planetas</a></div>
        </div>
        """
        return render_template_string(base_html, title=f"{p['nome']} - Explorando o Espaço", content=content)
    else:
        content = "<div class='section'><h2>Planeta não encontrado</h2></div>"
        return render_template_string(base_html, title="Erro", content=content)

@app.route('/galaxias')
def galaxias():
    return "<h2>Seção de Galáxias (em construção)</h2>"

@app.route('/nebulosas')
def nebulosas():
    return "<h2>Seção de Nebulosas (em construção)</h2>"

# ------------------------------
# Run
# ------------------------------
if __name__ == '__main__':
    app.run(debug=True)
