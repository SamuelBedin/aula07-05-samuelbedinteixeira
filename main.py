from view.views import (
    MenuPrincipalView, CinemaView, FilmeView, SessaoView, RegistroPublicoView
)
from controller.controllers import (
    CinemaController, FilmeController, SessaoController, RegistroPublicoController
)


def submenu_cinema():
    view = CinemaView()
    ctrl = CinemaController(view)
    while True:
        view.mostrar_menu()
        opcao = input("Opção: ").strip()
        if opcao == "1":
            ctrl.cadastrar()
        elif opcao == "2":
            ctrl.listar()
        elif opcao == "0":
            break
        else:
            view.mostrar_mensagem("Opção inválida.")


def submenu_filme():
    view = FilmeView()
    ctrl = FilmeController(view)
    while True:
        view.mostrar_menu()
        opcao = input("Opção: ").strip()
        if opcao == "1":
            ctrl.cadastrar()
        elif opcao == "2":
            ctrl.listar()
        elif opcao == "0":
            break
        else:
            view.mostrar_mensagem("Opção inválida.")


def submenu_sessao():
    view = SessaoView()
    ctrl = SessaoController(view)
    while True:
        view.mostrar_menu()
        opcao = input("Opção: ").strip()
        if opcao == "1":
            ctrl.cadastrar()
        elif opcao == "2":
            ctrl.listar()
        elif opcao == "0":
            break
        else:
            view.mostrar_mensagem("Opção inválida.")


def submenu_publico():
    view = RegistroPublicoView()
    ctrl = RegistroPublicoController(view)
    while True:
        view.mostrar_menu()
        opcao = input("Opção: ").strip()
        if opcao == "1":
            ctrl.registrar()
        elif opcao == "2":
            ctrl.relatorio_filme()
        elif opcao == "3":
            ctrl.relatorio_cinema()
        elif opcao == "0":
            break
        else:
            view.mostrar_mensagem("Opção inválida.")


def main():
    menu = MenuPrincipalView()
    while True:
        menu.mostrar_menu()
        opcao = input("Opção: ").strip()
        if opcao == "1":
            submenu_cinema()
        elif opcao == "2":
            submenu_filme()
        elif opcao == "3":
            submenu_sessao()
        elif opcao == "4":
            submenu_publico()
        elif opcao == "0":
            print("Encerrando o sistema. Até logo!")
            break
        else:
            menu.mostrar_mensagem("Opção inválida.")


if __name__ == "__main__":
    main()
