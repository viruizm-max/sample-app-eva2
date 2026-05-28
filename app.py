from http.server import BaseHTTPRequestHandler, HTTPServer

class PaginaEvaluacion(BaseHTTPRequestHandler):
    def do_GET(self):
        contenido = """
<!DOCTYPE html>
<html>
<head>
    <meta charset="UTF-8">
    <title>Evaluación N°2 DRY7122</title>
</head>
<body>
    <h1>Aplicación Web de Muestra</h1>
    <h2>Docker y CI/CD - Jenkins</h2>
    <p>La aplicación se encuentra funcionando correctamente en el puerto 9999.</p>
    <p>Evaluación N°2 DRY7122 - Vicente Ruiz</p>
</body>
</html>
"""
        self.send_response(200)
        self.send_header("Content-type", "text/html; charset=utf-8")
        self.end_headers()
        self.wfile.write(contenido.encode("utf-8"))

if __name__ == "__main__":
    servidor = HTTPServer(("0.0.0.0", 9999), PaginaEvaluacion)
    print("Servidor web iniciado en el puerto 9999")
    servidor.serve_forever()
