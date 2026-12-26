import flet as ft

def main (page: ft.Page):

    numero1 = ft.TextField(
    label="Número 01",
    hint_text="Digite o número",
    width=350
    )

    numero2 = ft.TextField(
    label="Número 02",
    hint_text="Digite o número",
    width=350
    )

    resultado = ft.TextField(
    label="Resultado",
    hint_text="",
    width=350
    )
    def calcular(e):
       resultado.value = str(int(numero1.value)+int(numero2.value))

    page.add(
     ft.Text("Calculadora - Somar",size=30,
        weight=ft.FontWeight.BOLD,
        color=ft.Colors.BLUE
    ),
    numero1,
    numero2,
    resultado,
    ft.Button(
        content="Resultado",
        icon=ft.Icons.CALCULATE,
        on_click=calcular
        ),
    )

ft.run(main)

