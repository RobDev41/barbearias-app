import flet as ft 
from login_cliente import login_cliente
from login_proprietario import login_proprietario

def main(page: ft.Page):
    page.title = "Barbearia ON"
    page.bgcolor = "#121212"
    page.padding = 0
    page.horizontal_alignment = ft.CrossAxisAlignment.STRETCH
    page.vertical_alignment = ft.MainAxisAlignment.CENTER
    logo = ft.Icon(ft.Icons.CONTENT_CUT, size=50, color="#D4AF37")
    titulo = ft.Text("Barbearia's", size=32, color="#D4AF37")
    subtitulo = ft.Text("Seu Estílo. Seu Horário.", size=16, color="#B0B0B0")
    def abrir_cliente_login(e):
        page.pop_dialog()
        page.clean()
        page.add(login_cliente(page, voltar_inicio))

    def abrir_proprietario_login(e):
        page.pop_dialog()
        page.clean()
        page.add(login_proprietario(page, voltar_inicio))
    def voltar_inicio(e):
        page.clean()
        page.add(tela)    

    def abrir_login(e):
        dialogo = ft.AlertDialog(bgcolor="#121212", title=ft.Text("Como deseja entrar?", color="#D4AF37"),
                          actions=[ ft.TextButton("Sou cliente.", style=ft.ButtonStyle(color="#D4AF37"), on_click=abrir_cliente_login),
                                    ft.TextButton("Sou proprietário.", style=ft.ButtonStyle(color="#D4AF37"), on_click=abrir_proprietario_login)])
        page.show_dialog(dialogo)       
    btn_entrar = ft.Button("Entrar", width=250, height=50, bgcolor="#D4AF37", color="#121212", on_click=abrir_login)
    def abrir_cadastro(e):
        dialogo_cadastro = ft.AlertDialog(bgcolor='#121212', title=ft.Text("Como deseja se cadastrar?", color="#D4AF37"),
                          actions=[ ft.TextButton("Como cliente.", style=ft.ButtonStyle(color="#D4AF37")),
                                    ft.TextButton("Como propiretário.", style=ft.ButtonStyle(color="#D4AF37"))])
        page.show_dialog(dialogo_cadastro)
    btn_cadastro = ft.Button("Cadastrar", width=250, height=50, bgcolor="#242424", color="#D4AF37", on_click=abrir_cadastro)
    background = ft.Image(src="background.png", fit=ft.BoxFit.COVER, top=0, bottom=0, left=0,right=0)
    overlay = ft.Container(bgcolor="#000000", opacity=0.5, top=0, bottom=0, left=0, right=0)
    conteudo = ft.Column(controls=[logo, titulo, subtitulo, btn_entrar, btn_cadastro],
                         alignment=ft.MainAxisAlignment.CENTER,
                         horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                         spacing=15,
                         top=0,
                         bottom=0,
                         left=0,
                         right=0)
    tela = ft.Stack(controls=[background, overlay, conteudo], expand=True)
    page.add(tela)
    
ft.run(main, assets_dir="assets")    
