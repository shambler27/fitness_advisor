from server.models import User
from server.schemas.user_schema import UserStats, WorkoutSettings, ProfileStatus
from server.utils.user_util import calculate_targets
from server.utils.exception_util import OnboardingStepRequired, OnboardingAlreadyStarted

class UserService:
    @staticmethod
    async def save_stats(data: UserStats, user: User):
        if user.profile_status != ProfileStatus.NEW:
            raise OnboardingAlreadyStarted()

        await user.set({
            User.stats: data,
            User.profile_status: ProfileStatus.SETTINGS_REQUIRED
        })

    @staticmethod
    async def save_settings(data: WorkoutSettings, user: User):
        if user.profile_status == ProfileStatus.COMPLETE:
            raise OnboardingAlreadyStarted()

        if not user.stats:
            raise OnboardingStepRequired()
        
        targets = calculate_targets(user.stats, data)

        await user.set({
            User.settings: data,
            User.targets: targets,
            User.profile_status: ProfileStatus.COMPLETE
        })

    