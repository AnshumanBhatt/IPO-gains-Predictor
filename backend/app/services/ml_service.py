import numpy as np
import lightgbm as lgb
import os
import logging

logger = logging.getLogger(__name__)

class MLService:
    def __init__(self, model_path: str = "ml/model.txt"):
        self.model_path = model_path
        self.model = None
        self.load_model()

    def load_model(self):
        if os.path.exists(self.model_path):
            try:
                self.model = lgb.Booster(model_file=self.model_path)
                logger.info("Model loaded successfully.")
            except Exception as e:
                logger.error(f"Failed to load model: {e}")
        else:
            logger.warning(f"Model file not found at {self.model_path}. Using dummy predictions.")

    def preprocess(self, qib, hni, rii, total, issue_size):
        # Feature engineering from notebook
        epsilon = 1e-5
        
        log_qib = np.log1p(qib)
        log_hni = np.log1p(hni)
        log_rii = np.log1p(rii)
        log_total = np.log1p(total)
        issue_size_log = np.log1p(issue_size)
        retail_qib_ratio = rii / (qib + epsilon)
        
        features = np.array([[
            log_qib,
            log_hni,
            log_rii,
            log_total,
            issue_size_log,
            retail_qib_ratio
        ]])
        return features

    def predict(self, qib, hni, rii, total, issue_size):
        features = self.preprocess(qib, hni, rii, total, issue_size)
        
        if self.model:
            # tailored for multi-class classification
            probs = self.model.predict(features)[0]
            # probs order: Loss, Flat, Moderate, High (based on confusion matrix in notebook)
            # Notebook index: ["Actual_Loss", "Actual_Flat", "Actual_Moderate", "Actual_High"]
            # So assuming 0: Loss, 1: Flat, 2: Moderate, 3: High
        else:
            # Dummy prediction
            probs = [0.1, 0.2, 0.3, 0.4] # Normalized in real scenario
            
        classes = ["Loss", "Flat", "Moderate", "High"]
        predicted_class = classes[np.argmax(probs)]
        
        return {
            "prob_loss": float(probs[0]),
            "prob_flat": float(probs[1]),
            "prob_moderate": float(probs[2]),
            "prob_high": float(probs[3]),
            "predicted_class": predicted_class
        }

ml_service = MLService()
