from enum import Enum

class GenderEnum(str, Enum):
    MALE = "male"
    FEMALE = "female"

class ActivityLevelEnum(str, Enum):
    SEDENTARY = "sedentary"
    LIGHT = "light"
    MODERATE = "moderate"
    ACTIVE = "active"
    VERY_ACTIVE = "very_active"