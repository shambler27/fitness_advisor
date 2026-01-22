from enum import Enum

class Gender(str, Enum):
    MALE = "male"
    FEMALE = "female"


class Goal(str, Enum):
    LOSE_WEIGHT = "lose_weight"
    MAINTAIN = "maintain"
    GAIN_MUSCLE = "gain_muscle"


class ActivityLevel(str, Enum):
    SEDENTARY = "sedentary"
    LIGHT = "light"
    MODERATE = "moderate"
    VERY_ACTIVE = "very_active"


class ExperienceLevel(str, Enum):
    BEGINNER = "beginner"
    INTERMEDIATE = "intermediate"
    ADVANCED = "advanced"


class EquipmentType(str, Enum):
    HOME_NO_GEAR = "home_no_gear"
    HOME_WITH_GEAR = "home_with_gear"
    GYM = "gym"


class ProfileStatus(str, Enum):
    NEW = "new"
    STATS_REQUIRED = "stats_required"
    SETTINGS_REQUIRED = "settings_required"
    COMPLETE = "complete"



class MuscleGroup(str, Enum):
    CHEST = "chest"
    BACK = "back"
    LEGS = "legs"
    SHOULDERS = "shoulders"
    BICEPS = "biceps"
    TRICEPS = "triceps"
    ABS = "abs"
    CARDIO = "cardio"

class MovementType(str, Enum):
    PUSH = "push"
    PULL = "pull"
    SQUAT = "squat"  
    HINGE = "hinge"
    ISOLATION = "isolation"
    PLANK = "plank"
    CARDIO = "cardio"

class ExerciseEquipment(str, Enum):
    NONE = "none"
    DUMBBELL = "dumbbell"
    BARBELL = "barbell"
    MACHINE = "machine"
    OTHER = "other"

class SetType(str, Enum):
    WARMUP = "warmup"
    WORKING = "working"
    DROPSET = "dropset"

class SplitType(str, Enum):
    FULL_BODY = "full_body"
    UPPER_LOWER = "upper_lower"
    PUSH_PULL_LEGS = "push_pull_legs"
    CARDIO_FOCUSED = "cardio_focused"