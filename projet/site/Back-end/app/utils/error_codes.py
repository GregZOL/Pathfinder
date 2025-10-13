from __future__ import annotations

from enum import Enum


class ErrorCode(str, Enum):
    # Plans
    PLAN_404 = "PLAN-404"
    PLAN_403 = "PLAN-403"
    PLAN_LOCKED = "PLAN-LOCKED"

    # Auth
    AUTH_EMAIL = "AUTH-EMAIL"
    AUTH_LOGIN = "AUTH-LOGIN"

    # Admin
    ADMIN_ONLY = "ADMIN-ONLY"
    ADMIN_EXISTS = "ADMIN-EXISTS"

    # Payments
    PAY_INVALID = "PAY-INVALID"
    PAY_GATEWAY = "PAY-GATEWAY"

    # Catalogue
    CAT_404 = "CAT-404"
    CAT_LIST = "CAT-LIST"

    # Assessments (MBTI)
    ASMT_QUEST_IO = "ASMT-QUEST-IO"
    ASMT_QUEST_FMT = "ASMT-QUEST-FMT"
    ASMT_QUEST_EMPTY = "ASMT-QUEST-EMPTY"
    ASMT_EMPTY = "ASMT-EMPTY"
    ASMT_RANGE = "ASMT-RANGE"

    # Analysis
    ANALYSIS_BAD_INPUT = "ANALYSIS-BAD-INPUT"
    ANALYSIS_NO_DATA = "ANALYSIS-NO-DATA"

    # Serveur générique
    SRV_500 = "SRV-500"
