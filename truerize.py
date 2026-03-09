import os as os
import json as json
from datetime import datetime as datetime
import warnings

warnings.filterwarnings("ignore")

from docx import Document
from docx.shared import Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH

from html2image import Html2Image
from IPython.display import Image as IPythonImage
from IPython.display import display as display
from IPython.display import HTML as HTML

import numpy as np
import pandas as pd
import polars as pl
import matplotlib.pyplot as plt
import seaborn as sns

import great_expectations as gx

from great_expectations.execution_engine import PandasExecutionEngine
from great_expectations.validator.validator import Validator
from great_expectations.core.expectation_suite import ExpectationSuite
from great_expectations.core.batch import RuntimeBatchRequest
from great_expectations.core import ExpectationSuiteValidationResult
from great_expectations.render.renderer import ValidationResultsPageRenderer
from great_expectations.render.view import DefaultJinjaPageView

from cerberus import Validator as CerberusValidator

import sklearn as sklearn

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.multioutput import MultiOutputClassifier

# =====================================================
# METRICS (CLASSIFICATION + REGRESSION)
# =====================================================
from sklearn.metrics import (
    classification_report,
    accuracy_score,
    hamming_loss,
    confusion_matrix,
    precision_score,
    recall_score,
    f1_score,
    mean_absolute_error,
    mean_squared_error,
    r2_score
)

# =====================================================
# MODELS
# =====================================================
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier, RandomForestRegressor
from sklearn.svm import SVC
from sklearn.linear_model import LogisticRegression
from sklearn.linear_model import LinearRegression

import xgboost as xgboost
from xgboost import XGBClassifier, XGBRegressor

# =====================================================
# EXPLAINABLE AI
# =====================================================
import shap as shap
import lime as lime
from lime.lime_tabular import LimeTabularExplainer

# =====================================================
# MODEL SAVING
# =====================================================
import pickle
import joblib as joblib

# =====================================================
# STATISTICS
# =====================================================
from scipy.stats import ks_2samp


__all__ = [

    # Standard
    "os",
    "json",
    "datetime",
    "warnings",

    # Document Utilities
    "Document",
    "Inches",
    "WD_ALIGN_PARAGRAPH",
    "Html2Image",
    "IPythonImage",
    "display",
    "HTML",

    # Core Data
    "np",
    "pd",
    "pl",
    "plt",
    "sns",

    # Great Expectations
    "gx",
    "PandasExecutionEngine",
    "Validator",
    "ExpectationSuite",
    "RuntimeBatchRequest",
    "ExpectationSuiteValidationResult",
    "ValidationResultsPageRenderer",
    "DefaultJinjaPageView",

    # Cerberus
    "CerberusValidator",

    # sklearn core
    "sklearn",
    "train_test_split",
    "LabelEncoder",
    "MultiOutputClassifier",

    # Metrics (Classification)
    "classification_report",
    "accuracy_score",
    "hamming_loss",
    "confusion_matrix",
    "precision_score",
    "recall_score",
    "f1_score",

    # Metrics (Regression)
    "mean_absolute_error",
    "mean_squared_error",
    "r2_score",

    # Models
    "DecisionTreeClassifier",
    "RandomForestClassifier",
    "RandomForestRegressor",
    "SVC",
    "LogisticRegression",
    "LinearRegression",

    # XGBoost
    "xgboost",
    "XGBClassifier",
    "XGBRegressor",

    # Explainable AI
    "shap",
    "lime",
    "LimeTabularExplainer",

    # Model Saving
    "pickle",
    "joblib",

    # Statistics
    "ks_2samp"
]
