from rich import print
from rich.panel import Panel
from rich.table import Table

import crud
from models import Aluno

def pausar():
    print()
    input("Pressione <ENTER> para continuar...")


def renderizar_tabela(lista: list[Aluno]) -> None:
    tabela = Table()
    
    tabela.add_column('ID')
    tabela.add_column('Nome')
    tabela.add_column('Nascimento')
    tabela.add_column('Curso')
    tabela.add_column('CR')


    for aluno in lista:
        nasc = f"{aluno.ano_nasc} ({aluno.idade} anos)"
        cr = float(aluno.cr)
        cor = "green" if cr >= 7 else "red"
        cr_formatado = f"[{cor}]{cr:4.1f}[/]"
        tabela.add_row(str(aluno.id), aluno.nome, nasc, aluno.curso, cr_formatado)

    print(tabela)

def exibir_menu() -> None:
    conteudo = (
        "[bold green]1[/] - Cadastar novo Aluno :memo:\n"
        "[bold green]2[/] - Listar todos os Alunos :clipboard:\n"
        "[bold green]3[/] - Buscar Aluno por Nome :mag:\n"
        "[bold green]4[/] - Atualizar CR do Aluno :pencil:\n"
        "[bold green]5[/] - Excluir Aluno :x:\n"
        "[bold red]0[/] - Sair do Sistema :door:\n"
    )
    painel = Panel(conteudo, title="[bold yellow]SISTEMA ESCOLAR",
                            subtitle="[dim]Escolha uma das opções[/]",
                            border_style="blue",
                            padding=(1,2)
                    )
    
    print(painel)

def main():    
    crud.inicializar_banco()

    while True:
        exibir_menu()
        opcao = input("\nEscolha uma opção: ").strip()

        match opcao:
            case "1":
                pass
            case "2": # Listar todos os alunos
                alunos = crud.listar_todos()
                renderizar_tabela(alunos)
                pausar()
            case "3":
                pass
            case "4":
                pass
            case "5":
                pass
            case "0":
                print("\n[bold cyan]Encerrando o sistema. Até logo! :wave:[/]")
                break
            case _:
                print("\n[bold red]:warning: Opção INVÁLIDA![/]")
                pausar()
if __name__ == "__main__":
    main()