from ultron.config.settings import settings
from ultron.core.logger import ultron_logger

ultron_logger.info("ULTRON Starting...")
ultron_logger.info(settings.model_dump())