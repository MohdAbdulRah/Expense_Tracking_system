import logging

def setuplogger(name,file='app.log',level=logging.DEBUG):
    logging.basicConfig(
        level=level,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        filename=file  # Optional: logs to file instead of console
    )

    # Create a logger
    logger = logging.getLogger(name)
    return logger