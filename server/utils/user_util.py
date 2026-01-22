from server.schemas.user_schema import UserStats, WorkoutSettings, CalorieTargets
from server.domain.enums import Gender, Goal, ActivityLevel

PAL_COEFFICIENTS = {
    ActivityLevel.SEDENTARY: 1.2,
    ActivityLevel.LIGHT: 1.375,
    ActivityLevel.MODERATE: 1.55,
    ActivityLevel.VERY_ACTIVE: 1.725,
}


def calculate_targets(stats: UserStats, settings: WorkoutSettings) -> CalorieTargets:
    # 1. BMR (Миффлин–Сан Жеор)
    bmr_calc = (
        10 * stats.weight +
        6.25 * stats.height -
        5 * stats.age +
        (5 if stats.gender == Gender.MALE else -161)
    )
    bmr_value = round(bmr_calc)

    # 2. TDEE
    pal = PAL_COEFFICIENTS[settings.activity_level]
    tdee_value = round(bmr_value * pal)

    # 3. Целевая калорийность
    if settings.goal == Goal.LOSE_WEIGHT:
        target_calories = tdee_value - 500
    elif settings.goal == Goal.GAIN_MUSCLE:
        target_calories = tdee_value + 300
    else:  # MAINTAIN
        target_calories = tdee_value

    min_calories = 1500 if stats.gender == Gender.MALE else 1200
    target_calories = max(target_calories, min_calories)

    # 4. Белок
    protein_multiplier = 2.0 if settings.goal != Goal.MAINTAIN else 1.8
    protein_g = stats.weight * protein_multiplier

    # 5. Жиры
    fat_g = stats.weight * 0.85

    # 6. Углеводы (остаток)
    protein_cal = protein_g * 4
    fat_cal = fat_g * 9
    carbs_cal = max(0, target_calories - protein_cal - fat_cal)
    carbs_g = carbs_cal / 4

    # 7. Проценты
    total_cal = protein_cal + fat_cal + carbs_cal
    protein_percent = round((protein_cal / total_cal) * 100)
    fat_percent = round((fat_cal / total_cal) * 100)
    carbs_percent = max(0, 100 - protein_percent - fat_percent)

    return CalorieTargets(
        bmr=bmr_value,
        tdee=tdee_value,
        target_calories=target_calories,
        target_protein_g=round(protein_g, 1),
        target_fat_g=round(fat_g, 1),
        target_carbs_g=round(carbs_g, 1),
        target_protein_percent=protein_percent,
        target_fat_percent=fat_percent,
        target_carbs_percent=carbs_percent,
    )