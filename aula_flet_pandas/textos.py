import flet as ft

def main (page: ft.Page):

    nome = ft.TextField(
    label="Nome Completo",
    hint_text="Digite seu nome",
    width=350
    )

    page.add(
     ft.Text("Sistemas de vendas",size=30,
        weight=ft.FontWeight.BOLD,
        color=ft.Colors.BLUE
    ),
    nome,
    ft.TextField(
        label="Nome Completo",
        hint_text="Digite seu nome",
        width=350
    ),
    ft.Button(
        content="Cadastrar",
        icon=ft.Icons.SAVE
     )
    )
  
       
    nome.value="Maria"

ft.run(main)

