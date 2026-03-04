import requests
from typing import List, Dict, Optional, Any

class ProductService:
    """Clase profesional para gestionar la comunicación con la API de Inventario."""
    
    def __init__(self, host: str = "localhost", port: int = 8000):
        # Usamos 'items' porque es lo que definimos en el backend nuevo
        self.base_url = f"http://{host}:{port}/items"
        self.timeout = 10
        self.session = requests.Session()

    def _handle_request(self, method: str, endpoint: str = "", **kwargs) -> Any:
        """Centraliza las peticiones para evitar repetir código (DRY)."""
        url = f"{self.base_url}/{endpoint}".strip("/")
        
        try:
            response = self.session.request(method, url, timeout=self.timeout, **kwargs)
            response.raise_for_status() 
            return response.json() if response.content else {}
        
        except requests.exceptions.HTTPError as err:
            return {"error": f"Error API: {err.response.status_code}"}
        except Exception as e:
            return {"error": str(e)}

    def fetch_all(self) -> List[Dict]:
        """Obtiene todos los productos del inventario."""
        return self._handle_request("GET")

# --- Función requerida por el paso 10.b ---

def list_products():
    """
    Esta función invoca al servicio y retorna la lista.
    Es la que te piden imprimir al final.
    """
    service = ProductService()
    return service.fetch_all()

# --- Bloque de ejecución (Paso 10.c) ---

if __name__ == "__main__":
    print(" Ejecutando consulta de inventario...")
    
    # Esta es la línea exacta que te pide tu instrucción:
    print(list_products())
