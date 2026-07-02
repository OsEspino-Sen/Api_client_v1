import  requests

api_url = "https://jsonplaceholder.typicode.com/users"

def obtener_usuarios():
        response = requests.get(api_url, timeout=10) 
        
        if response.status_code == 200:
            return response.json()
        else:
            return []

# Alias to support user's snippet import
obtener_usuarios_api = obtener_usuarios
        