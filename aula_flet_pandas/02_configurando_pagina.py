import flet as ft

def main (page: ft.Page):
    page.title = "Configurações da página"
    page.theme_mode= ft.ThemeMode.LIGHT
    page.padding = 30
    page.spacing = 20
    page.bgcolor = ft.Colors.GREY_400
    page.window.width=900
    page.window.height = 600

    page.add(
        ft.Text("Apresentação Flet", size=30,
                weight=ft.FontWeight.BOLD,
                color=ft.Colors.BLUE_GREY_600),
        ft.Text(
            "Desenvolvimento de interfaces com Python",
            color=ft.Colors.BLACK_54,

        )
    )
ft.run(main)