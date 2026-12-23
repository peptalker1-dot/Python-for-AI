#Frozen dataclass
from dataclasses import dataclass


@dataclass(frozen=True)
class ModelConfig:

    model: str
    temperature: float


config = ModelConfig("GPT", 0.7)

# config.temperature = 1.0
# FrozenInstanceError
#AI engineering applications
#Dataclasses are useful for:
#- Model configuration
#- Agent configuration
#- Request objects
#- Internal data structures
#- Application settings
