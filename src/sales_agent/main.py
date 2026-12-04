from .cli import run_cli

def main():
    try:
        run_cli()
    except ValueError as error:
        print(f"\nERRO DE VALIDAÇÃO: {error}")
    except RuntimeError as error:
        print(f"\nERRO DE COMUNICAÇÃO: {error}")
    except KeyboardInterrupt:
        print("\nOperação cancelada pelo usuário.")

if __name__ == "__main__":
    main()