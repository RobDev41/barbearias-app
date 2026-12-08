import flet as ft

def login_proprietario(page: ft.Page, voltar):
    page.title = "Barbearia's"
    page.bgcolor = "#121212"
    page.padding=0
    titulo = ft.Text("Login Proprietário", size=30, color="#d4af37", weight=ft.FontWeight.BOLD)
    email = ft.TextField(label="E-mail", width=300, height=50, border_color="#d4af37",
                         color="white", border_radius=10)
    senha = ft.TextField(label="Senha", width=300,height=50, border_color="#d4af37",
                         color="white", border_radius=10, password=True, can_reveal_password=True)
    btn_entrar = ft.Button("Entrar", width=300, height=50, bgcolor="#d4af37", color="#121212")
    btn_voltar = ft.TextButton("Voltar", style=ft.ButtonStyle(color="#d4af37"), icon=ft.Icons.ARROW_BACK, on_click=voltar)
    conteudo = ft.Column(controls = [titulo, email, senha, btn_entrar, btn_voltar],
                         alignment=ft.MainAxisAlignment.CENTER,
                         horizontal_alignment=ft.CrossAxisAlignment.CENTER, 
                          spacing=15, expand=True, top=0, bottom=0, left=0, right=0 )
    background = ft.Image(src="background.png", fit=ft.BoxFit.COVER, top=0, bottom=0, left=0, right=0)
    overlay = ft.Container(bgcolor="#000000", opacity=0.5, top=0, bottom=0, left=0, right=0)
    tela = ft.Stack(controls=[background, overlay, conteudo], 
                              expand=True)
    return tela
