import logging
import os
from datetime import datetime

class LogGen:
    @staticmethod
    def loggen():
        if not os.path.exists("logs"):
            os.makedirs("logs")

        log_file = f"logs/test_log_{datetime.now().strftime('%Y-%m-%d_%H-%M-%S')}.log"

        logging.basicConfig(
            filename=log_file,
            format="%(asctime)s : %(levelname)s : %(message)s",
            level=logging.INFO
        )

        logger = logging.getLogger()
        return logger
