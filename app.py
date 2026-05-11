from flask import Flask, request, render_template_string

app = Flask(__name__)

# DISEÑO ACTUALIZADO: Adaptable para PC y Celulares (Responsive)
DISEÑO_WEB = """
<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Conversor Binario B/N</title>
    
    <link rel="icon" type="image/png" href="/static/favicon.png">
    
    <style>
        /* ========================================================= */
        /* ESTILOS GENERALES (LAPTOP / ESCRITORIO)                   */
        /* ========================================================= */
        body { 
            font-family: 'Courier New', Courier, monospace; 
            background-image: url('/static/fondo.jpg'); 
            background-size: cover; 
            background-position: center; 
            background-attachment: fixed;
            background-color: #cccccc; 
            color: #000000; 
            margin: 0; 
            padding: 40px; 
        }
        .contenedor { 
            max-width: 750px; 
            margin: 0 auto; 
            background: rgba(255, 255, 255, 0.95); 
            padding: 30px; 
            border: 4px solid #000000; 
            box-shadow: 10px 10px 0px #000000; 
            box-sizing: border-box; /* Evita que el contenedor desborde en móviles */
        }
        .autor {
            text-align: center;
            font-size: 14px;
            text-transform: uppercase;
            font-weight: bold;
            letter-spacing: 3px;
            margin-bottom: 5px; 
            color: #333333;
        }
        .logo {
            display: block;
            margin: 0 auto 15px auto;
            max-width: 150px;
            height: auto;
        }
        h1 { text-align: center; text-transform: uppercase; border-bottom: 4px solid #000000; padding-bottom: 15px; letter-spacing: 2px; margin-top: 0;}
        p.info { text-align: center; font-weight: bold; font-size: 16px; }
        form { display: flex; flex-direction: column; gap: 15px; margin-top: 30px; }
        input[type="text"] { padding: 15px; font-size: 18px; border: 2px solid #000000; background: #ffffff; color: #000000; outline: none; font-family: 'Courier New', monospace; font-weight: bold; width: 100%; box-sizing: border-box;}
        input[type="text"]:focus { background: #e0e0e0; }
        button { padding: 15px; font-size: 18px; font-weight: bold; background: #000000; color: #ffffff; border: 2px solid #000000; cursor: pointer; text-transform: uppercase; font-family: 'Courier New', monospace; transition: 0.2s; width: 100%; box-sizing: border-box;}
        button:hover { background: #ffffff; color: #000000; }
        .resultados { margin-top: 30px; padding: 20px; border: 2px dashed #000000; }
        .bloque-codigo { background: #000000; color: #ffffff; padding: 15px; border-radius: 0px; word-wrap: break-word; letter-spacing: 1px; font-size: 16px; margin-bottom: 15px; font-weight: bold; }
        h3 { text-transform: uppercase; border-bottom: 2px solid #000000; padding-bottom: 5px; margin-top: 0; }
        hr { border: 1px solid #000000; margin: 20px 0; }
        .etiqueta { font-weight: bold; font-size: 14px; text-transform: uppercase; margin-bottom: 5px; display: block; }

        /* ========================================================= */
        /* ESTILOS PARA CELULARES Y PANTALLAS PEQUEÑAS (RESPONSIVE) */
        /* ========================================================= */
        @media (max-width: 600px) {
            body {
                padding: 10px; /* Reducimos el espacio a los lados en celular */
            }
            .contenedor {
                padding: 15px;
                border: 3px solid #000000;
                box-shadow: 5px 5px 0px #000000; /* Sombra más corta para que no corte la pantalla */
            }
            h1 {
                font-size: 20px; /* Título un poco más pequeño */
                letter-spacing: 1px;
            }
            p.info {
                font-size: 14px;
            }
            input[type="text"], button {
                font-size: 16px;
                padding: 12px;
            }
            .bloque-codigo {
                font-size: 14px; /* Letra un poco más chica para que entren los números largos */
                padding: 10px;
                letter-spacing: 0px;
            }
            .logo {
                max-width: 120px;
            }
            .autor {
                font-size: 12px;
            }
            .resultados {
                padding: 15px;
            }
        }
    </style>
</head>
<body>
    <div class="contenedor">
        
        <div class="autor">( eduardo rendon )</div>
        <img src="/static/logo.jpg" alt="Logo" class="logo">
        
        <h1>Sistema Conversor Binario</h1>
        <p class="info">INGRESE TEXTO, NÚMEROS O CÓDIGO BINARIO</p>
        
        <form method="POST">
            <input type="text" name="entrada" value="{{ entrada }}" placeholder="> Escriba datos aquí..." required autocomplete="off" autofocus>
            <button type="submit">EJECUTAR CONVERSIÓN</button>
        </form>

        {% if modo %}
        <div class="resultados">
            <h3>MODO: {{ modo }}</h3>
            
            {% if modo == 'Binario a Texto/Número' %}
                <span class="etiqueta">1. Traducción a Símbolos/Texto (ASCII):</span>
                <div class="bloque-codigo">{{ texto_descifrado }}</div>

                <span class="etiqueta">2. Traducción a Números Decimales (Separados):</span>
                <div class="bloque-codigo">{{ numeros_decimales }}</div>

                <hr>
                <span class="etiqueta">3. Valor Matemático Total (Si todo el binario fuera un solo número):</span>
                <div class="bloque-codigo">{{ numero_total }}</div>

            {% else %}
                {% if es_numero %}
                    <span class="etiqueta">VALOR MATEMÁTICO EXACTO DEL NÚMERO:</span>
                    <div class="bloque-codigo">{{ math_puro }}</div>
                {% else %}
                    <span class="etiqueta">1. MATEMÁTICO (SEPARADO):</span>
                    <div class="bloque-codigo">{{ math_sep }}</div>
                    
                    <span class="etiqueta">2. MATEMÁTICO (JUNTO):</span>
                    <div class="bloque-codigo">{{ math_junto }}</div>
                {% endif %}
            {% endif %}
        </div>
        {% endif %}
    </div>
</body>
</html>
"""

def es_codigo_binario(texto):
    permitidos = {'0', '1', ' '}
    return all(c in permitidos for c in texto) and len(texto.replace(" ", "")) > 0

def traducir_binario(binario_str):
    binario_str = binario_str.strip()
    try:
        numero_total = str(int(binario_str.replace(" ", ""), 2))
    except ValueError:
        numero_total = "Error matemático"

    if ' ' in binario_str:
        bloques = binario_str.split()
    else:
        bloques = [binario_str[i:i+8] for i in range(0, len(binario_str), 8)]
    
    texto_resultado = ""
    numeros_resultado = []
    
    for bloque in bloques:
        try:
            num = int(bloque, 2)
            numeros_resultado.append(str(num))
            if num >= 32 and num <= 126 or num >= 160:
                texto_resultado += chr(num)
            else:
                texto_resultado += f" [Símbolo Oculto: {num}] "
        except ValueError:
            texto_resultado += "[?]"
            numeros_resultado.append("?")
            
    return texto_resultado, " ".join(numeros_resultado), numero_total

@app.route('/', methods=['GET', 'POST'])
def inicio():
    if request.method == 'POST':
        entrada = request.form.get('entrada', '')
        
        if es_codigo_binario(entrada):
            texto_final, num_decimales, num_total = traducir_binario(entrada)
            return render_template_string(DISEÑO_WEB, entrada=entrada, modo="Binario a Texto/Número", 
                                          texto_descifrado=texto_final, 
                                          numeros_decimales=num_decimales, 
                                          numero_total=num_total)
        else:
            caracteres = list(entrada)
            math_sep = " ".join([bin(ord(c))[2:] for c in caracteres])
            math_junto = "".join([bin(ord(c))[2:] for c in caracteres])
            
            es_numero = entrada.isdigit()
            math_puro = bin(int(entrada))[2:] if es_numero else ""
            
            return render_template_string(DISEÑO_WEB, entrada=entrada, modo="Texto/Número a Binario", 
                                          math_sep=math_sep, math_junto=math_junto,
                                          es_numero=es_numero, math_puro=math_puro)
            
    return render_template_string(DISEÑO_WEB, entrada="", modo=None)

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
