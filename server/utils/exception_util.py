from fastapi import status

class AppException(Exception):
    status_code: int = status.HTTP_500_INTERNAL_SERVER_ERROR
    message: str = "Internal server error"


# Auth Exceptions:
class UserAlreadyExists(AppException):
    status_code = status.HTTP_409_CONFLICT
    message = "User with this email already exists"

class InvalidLoginCredentials(AppException):
    status_code = status.HTTP_400_BAD_REQUEST
    message = "Incorrect email or password"

class InvalidRefreshToken(AppException):
    status_code = status.HTTP_400_BAD_REQUEST
    message = "Invalid refresh token"

# Auth Dependency Exceptions:
class InvalidTokenType(AppException):
    status_code = status.HTTP_401_UNAUTHORIZED
    message = "Invalid token type"

class InvalidTokenPayload(AppException):
    status_code = status.HTTP_401_UNAUTHORIZED
    message = "Invalid token payload"

class TokenExpired(AppException):
    status_code = status.HTTP_401_UNAUTHORIZED
    message = "Token expired"

class InvalidToken(AppException):
    status_code = status.HTTP_401_UNAUTHORIZED
    message = "Invalid token"

class InvalidUserId(AppException):
    status_code = status.HTTP_401_UNAUTHORIZED
    message = "Invalid user ID"

class UserNotFound(AppException):
    status_code = status.HTTP_401_UNAUTHORIZED
    message = "User not found"

# User Exceptions:
class OnboardingStepRequired(AppException):
    status_code = status.HTTP_400_BAD_REQUEST
    message = "UserStats not found"

class OnboardingAlreadyStarted(AppException):
    status_code = status.HTTP_400_BAD_REQUEST
    message = "Onboarding already started"

# Program Exceptions:
class ExerciseNotFound(AppException):
    status_code = status.HTTP_404_NOT_FOUND
    message = "Exercise not found"
