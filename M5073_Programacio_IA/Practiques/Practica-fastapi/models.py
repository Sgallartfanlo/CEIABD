from pydantic import BaseModel, Field
from typing import Optional, Literal


class PenguinBase(BaseModel):

    species: Literal["Adelie", "Chinstrap", "Gentoo"]

    island: Literal["Biscoe", "Dream", "Torgersen"]

    bill_length_mm: Optional[float] = Field(
        default=None, gt=0, le=100
    )

    bill_depth_mm: Optional[float] = Field(
        default=None, gt=0, le=50
    )

    flipper_length_mm: Optional[float] = Field(
        default=None, gt=0, le=300
    )

    body_mass_g: Optional[float] = Field(
        default=None, gt=0, le=10000
    )

    sex: Optional[Literal["Male", "Female"]] = None


class PenguinCreate(PenguinBase):
    pass


class Penguin(PenguinBase):
    id: int = Field(gt=0)