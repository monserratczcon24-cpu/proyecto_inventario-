from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel
from typing import Optional, List

app = FastAPI(title="TechGear Inventory API", version="1.0.2")

# --- Modelos de Datos ---
class Producto(BaseModel):
    id: Optional[str] = None
    nombre: str
    categoria: str
    precio: float
    en_oferta: bool = False

# --- "Base de Datos" 
CATALOGO_TECH = {
    "SKU-101": {"id": "SKU-101", "nombre": "Monitor 4K 27''", "categoria": "Periféricos", "precio": 4500.50, "en_oferta": True},
    "SKU-102": {"id": "SKU-102", "nombre": "Teclado Mecánico RGB", "categoria": "Accesorios", "precio": 1200.00, "en_oferta": False},
    "SKU-103": {"id": "SKU-103", "nombre": "Mouse Inalámbrico", "categoria": "Accesorios", "precio": 850.00, "en_oferta": False}
}

# --- Endpoints ---

@app.get("/items/", response_model=List[Producto])
async def listar_inventario(skip: int = 0, limit: int = 10):
    """Retorna la lista completa de componentes tech."""
    return list(CATALOGO_TECH.values())[skip : skip + limit]

@app.get("/items/{item_id}", response_model=Producto)
async def consultar_item(item_id: str):
    if item_id not in CATALOGO_TECH:
        raise HTTPException(status_code=404, detail="El componente no existe en el sistema")
    return CATALOGO_TECH[item_id]

@app.post("/items/", status_code=status.HTTP_201_CREATED)
async def registrar_item(producto: Producto):
    # Generar un ID único basado en prefijo
    nuevo_sku = f"SKU-{100 + len(CATALOGO_TECH) + 1}"
    
    nuevo_producto = producto.dict()
    nuevo_producto["id"] = nuevo_sku
    
    CATALOGO_TECH[nuevo_sku] = nuevo_producto
    return {"status": "success", "data": nuevo_producto}

@app.put("/items/{item_id}")
async def modificar_item(item_id: str, payload: Producto):
    if item_id not in CATALOGO_TECH:
        raise HTTPException(status_code=404, detail="No se puede actualizar un item inexistente")
    
    # Actualizamos manteniendo el ID original
    actualizacion = payload.dict()
    actualizacion["id"] = item_id
    CATALOGO_TECH[item_id] = actualizacion
    return {"message": "Registro actualizado correctamente"}

@app.delete("/items/{item_id}")
async def remover_item(item_id: str):
    if CATALOGO_TECH.pop(item_id, None):
        return {"detail": f"Item {item_id} removido del catálogo"}
    raise HTTPException(status_code=404, detail="Item no encontrado")