import logging
from venv import logger


class Logen:
    @staticmethod
    def loggen():
        logging.basicConfig(filename='.\\Loggs\\automationLogs', format='%(asctime)s:%(Levelnae)s',datefmt='%m/%d/%Y %I:%M:%S:%P')
        logger.setLevel(logging.INFO)

        return logger
