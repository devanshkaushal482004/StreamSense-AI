import os
import logging
from datetime import datetime

LOG_DIR = os.path.join(os.path.dirname(__file__), 'logs')
if not os.path.exists(LOG_DIR):
    os.makedirs(LOG_DIR)

def update_train_log(model_name, metrics, status):
    """
    Log training results.
    """
    log_file = os.path.join(LOG_DIR, 'train-test.log')
    formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
    
    logger = logging.getLogger('train_logger')
    logger.setLevel(logging.INFO)
    
    # Avoid duplicate handlers
    if not logger.handlers:
        fh = logging.FileHandler(log_file)
        fh.setFormatter(formatter)
        logger.addHandler(fh)
        
    logger.info(f"Model: {model_name}, Status: {status}, Metrics: {metrics}")

def update_predict_log(country, prediction, time_taken):
    """
    Log prediction requests.
    """
    log_file = os.path.join(LOG_DIR, 'predict.log')
    formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
    
    logger = logging.getLogger('predict_logger')
    logger.setLevel(logging.INFO)
    
    if not logger.handlers:
        fh = logging.FileHandler(log_file)
        fh.setFormatter(formatter)
        logger.addHandler(fh)
        
    logger.info(f"Country: {country}, Prediction: {prediction}, Time_ms: {time_taken}")
