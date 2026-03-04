import flet as ft
from app.services.transacciones_api_productos import ProductService

def main(page: ft.Page):
    page.title = "Panel de Inventario Tech"
    page.theme_mode = ft.ThemeMode.LIGHT
    page.padding = 20
    
    # Instanciamos el servicio que ya programaste
    api = ProductService()
    
    # Título de la App
    titulo = ft.Text("Inventario de Productos", size=30, weight=ft.FontWeight.BOLD)
    lista_productos = ft.ListView(expand=1, spacing=10, padding=20)

    def cargar_datos(e=None):
        lista_productos.controls.clear()
        # Llamamos a la función que ya probaste en la terminal
        productos = api.fetch_all()
        
        if isinstance(productos, list):
            for p in productos:
                lista_productos.controls.append(
                    ft.ListTile(
                        leading=ft.Icon(ft.icons.CHIP_OUTLINED),
                        title=ft.Text(p['nombre']),
                        subtitle=ft.Text(f"Categoría: {p['categoria']} - Precio: ${p['precio']}"),
                        trailing=ft.Badge(content=ft.Text("Oferta")) if p['en_oferta'] else None,
                        bgcolor=ft.colors.BLUE_50,
                    )
                )
        else:
            lista_productos.controls.append(ft.Text("Error al conectar con la API"))
        
        page.update()

    # Botón para refrescar
    btn_refrescar = ft.ElevatedButton("Actualizar Lista", icon=ft.icons.REFRESH, on_click=cargar_datos)

    page.add(
        titulo,
        btn_refrescar,
        lista_productos
    )
    
    # Cargar datos al iniciar
    cargar_datos()

if __name__ == "__main__":
    ft.app(target=main)