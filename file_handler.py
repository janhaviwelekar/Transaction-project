import logging

class TransactionFileHandler:
    """Requirement: Custom context manager for safe file handling."""
    def __init__(self, filename, mode):
        self.filename = filename
        self.mode = mode
        self.file = None

    def __enter__(self):
        logging.info(f"Context Manager: Opening {self.filename}")
        self.file = open(self.filename, self.mode, newline='')
        return self.file

    def __exit__(self, exc_type, exc_val, exc_tb):
        if self.file:
            self.file.close()
            logging.info(f"Context Manager: Closed {self.filename}")
        if exc_type:
            logging.error(f"Error occurred during file operation: {exc_val}")
        return False 