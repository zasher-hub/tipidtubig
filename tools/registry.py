"""Declare each callable tool once. Its schema also validates incoming arguments."""

from dataclasses import dataclass
from typing import Callable

from pydantic import BaseModel, ConfigDict, Field

from tools.calculators import estimate_bill, estimate_usage, leak_loss
from tools.retrieval import search_knowledge


@dataclass(frozen=True)
class Tool:
    description: str
    inputs: type[BaseModel]
    run: Callable

    def declaration(self, name):
        return {
            "name": name,
            "description": self.description,
            "parameters": self.inputs.model_json_schema(),
        }


class Inputs(BaseModel):
    model_config = ConfigDict(extra="forbid")


class SearchInput(Inputs):
    query: str = Field(min_length=2, max_length=200)


class UsageInput(Inputs):
    people: int = Field(ge=1, le=30)
    shower_minutes: float = Field(ge=0, le=120, description="Minutes per person per shower")
    laundry_loads_per_week: float = Field(ge=0, le=100)
    dish_tap_minutes_per_day: float = Field(ge=0, le=600)


class BillInput(Inputs):
    liters_per_day: float = Field(ge=0, le=100000)
    rate_per_cubic_meter: float = Field(gt=0, le=1000, description="PHP, given by the user")


class LeakInput(Inputs):
    drips_per_minute: float = Field(gt=0, le=600)
    rate_per_cubic_meter: float = Field(gt=0, le=1000, description="PHP, given by the user")


TOOLS: dict[str, Tool] = {
    "search_knowledge": Tool("Search water-saving, leak, storage and treatment notes.", SearchInput, search_knowledge),
    "estimate_usage": Tool("Estimate household water use per day.", UsageInput, estimate_usage),
    "estimate_bill": Tool("Estimate the monthly water cost.", BillInput, estimate_bill),
    "leak_loss": Tool("Estimate water and money lost to a dripping faucet.", LeakInput, leak_loss),
}
