from enum import Enum
from pydantic import BaseModel, Field
from typing import Optional

# ------------------------
# Enums for Categorical Fields
# ------------------------

class ParentalInvolvementEnum(str, Enum):
    low = "Low"
    medium = "Medium"
    high = "High"

class AccessToResourcesEnum(str, Enum):
    poor = "Poor"
    average = "Average"
    good = "Good"

class ExtracurricularActivitiesEnum(str, Enum):
    yes = "Yes"
    no = "No"

class MotivationLevelEnum(str, Enum):
    low = "Low"
    medium = "Medium"
    high = "High"

class InternetAccessEnum(str, Enum):
    yes = "Yes"
    no = "No"

class FamilyIncomeEnum(str, Enum):
    low = "Low"
    medium = "Medium"
    high = "High"

class TeacherQualityEnum(str, Enum):
    low = "Low"
    medium = "Medium"
    high = "High"

class SchoolTypeEnum(str, Enum):
    public = "Public"
    private = "Private"

class PeerInfluenceEnum(str, Enum):
    positive = "Positive"
    neutral = "Neutral"
    negative = "Negative"

class LearningDisabilitiesEnum(str, Enum):
    yes = "Yes"
    no = "No"

class ParentalEducationLevelEnum(str, Enum):
    primary = "Primary"
    secondary = "Secondary"
    tertiary = "Tertiary"

class DistanceFromHomeEnum(str, Enum):
    near = "Near"
    moderate = "Moderate"
    far = "Far"

class GenderEnum(str, Enum):
    male = "Male"
    female = "Female"


# ------------------------
# Pydantic Models
# ------------------------

class StudentInput(BaseModel):
    # Numeric fields
    Hours_Studied: Optional[int] = Field(default=25)
    Attendance: Optional[int] = Field(default=75)
    Sleep_Hours: Optional[int] = Field(default=7)
    Previous_Scores: Optional[int] = Field(default=60)
    Tutoring_Sessions: Optional[int] = Field(default=5)
    Physical_Activity: Optional[int] = Field(default=2)

    # Categorical fields
    Parental_Involvement: ParentalInvolvementEnum = ParentalInvolvementEnum.medium
    Access_to_Resources: AccessToResourcesEnum = AccessToResourcesEnum.average
    Extracurricular_Activities: ExtracurricularActivitiesEnum = ExtracurricularActivitiesEnum.yes
    Motivation_Level: MotivationLevelEnum = MotivationLevelEnum.medium
    Internet_Access: InternetAccessEnum = InternetAccessEnum.yes
    Family_Income: FamilyIncomeEnum = FamilyIncomeEnum.medium
    Teacher_Quality: TeacherQualityEnum = TeacherQualityEnum.medium
    School_Type: SchoolTypeEnum = SchoolTypeEnum.public
    Peer_Influence: PeerInfluenceEnum = PeerInfluenceEnum.neutral
    Learning_Disabilities: LearningDisabilitiesEnum = LearningDisabilitiesEnum.no
    Parental_Education_Level: ParentalEducationLevelEnum = ParentalEducationLevelEnum.secondary
    Distance_from_Home: DistanceFromHomeEnum = DistanceFromHomeEnum.moderate
    Gender: GenderEnum = GenderEnum.female


class PredictionResponse(BaseModel):
    predicted_target: float
