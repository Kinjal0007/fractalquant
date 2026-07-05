import typer

app = typer.Typer(name="fq", help="fractalquant CLI")


@app.callback()
def main() -> None:
    pass


def entrypoint() -> None:
    app()


if __name__ == "__main__":
    entrypoint()
