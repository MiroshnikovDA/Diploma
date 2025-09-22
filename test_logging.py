import logging

logging.basicConfig(level=logging.ERROR, filename="py_log.log",filemode="w",format="%(asctime)s %(levelname)s %(message)s")

logging.debug("A DEBUG Message")
logging.info("An INFO")
logging.warning("A WARNING")
logging.error("An ERROR")
logging.critical("A message of CRITICAL severity")

try:
    0/0
    logging.info(f"x/y successful with result: {0/0}.")
except ZeroDivisionError as err:
    logging.exception("ZeroDivisionError")