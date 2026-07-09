import logging


def configurar_logger():
    """Configura o logger para registrar os logs em um arquivo e no console."""
    format = "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
    logger = logging.getLogger("app")
    logger.setLevel(logging.DEBUG)

    if not logger.handlers:
        # Cria o handler para registrar os logs em um arquivo.
        file_handler = logging.FileHandler(
            filename="app.log",
            mode="a",
            encoding="utf-8",
        )
        file_handler.setFormatter(logging.Formatter(format))

        # Cria o handler para registrar os logs no console.
        stream_handler = logging.StreamHandler()
        stream_handler.setFormatter(logging.Formatter(format))

        # Adiciona os handlers ao logger.
        logger.addHandler(file_handler)
        logger.addHandler(stream_handler)

    return logger
