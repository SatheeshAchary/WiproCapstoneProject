import logging

def get_logger():

    logger = logging.getLogger()
    logger.setLevel(logging.INFO)


    if not logger.handlers:

        file_handler = logging.FileHandler(
            "C:/Users/WINDOW 11/PycharmProjects/WiproCapstoneProject/logs/automation.log"
        )

        formatter = logging.Formatter(
            "%(asctime)s : %(levelname)s : %(name)s : %(message)s"
        )

        file_handler.setFormatter(formatter)

        logger.addHandler(file_handler)

    return logger