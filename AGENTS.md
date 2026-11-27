# ABM project context

## Project purpose

This workspace contains an Agent-Based Model of community water access during recovery from water-network disruption in Turin.

Current research question:

> What is the effect of prioritising the repair of damaged water pipes near elderly resident groups, compared with random repair prioritisation, on water accessibility during recovery from a water-supply disruption, as measured by the percentage of water need met for elderly residents and the overall population?

## Main model location

The executable model is in `Base_model/`.

Read these files first when answering questions about model behaviour:

1. `Base_model/model/model.py` — parameters, initialization, timestep order and stopping condition.
2. `Base_model/model/agents.py` — resident-group and Municipality classes and attributes.
3. `Base_model/model/agent_functions.py` — resident decisions and Municipality observation.
4. `Base_model/model/model_functions.py` — group creation, social network and data collection.
5. `Base_model/engine/infrastructure.py` — water network, hydraulic updates and recovery interface.
6. `Base_model/engine/damage_and_repair.py` — initial pipe damage and current repair schedule.
7. `Base_model/tests/test_model.py` — verified expected behaviour.

Supporting explanations and flowcharts are in `docs/flowcharts/`.

## Important current-model facts

- Resident agents represent groups, not individuals.
- Default profiles are 25% `elderly` with a 300 m walking limit and 75% `other` with a 1,000 m limit.
- These elderly fractions are teaching assumptions, not spatial demographic data.
- The Municipality observes but does not act.
- There is currently no repair agent.
- Broken pipes and their repair order are randomly selected at initialization.
- Scheduled repairs are distributed over `recovery_days` and occur after resident actions in each timestep.
- Repairs affect resident water access in the next timestep.
- The proposed elderly-priority repair system is documented but not yet implemented.

## Accuracy rule

When answering questions, distinguish clearly between:

1. behaviour currently implemented in the code;
2. proposed changes for the elderly-priority repair strategy;
3. assumptions that still require empirical demographic data.

Do not describe proposed repair-agent behaviour as already implemented.

## Verification

Run tests from `Base_model/` with:

```powershell
python -m pytest tests -q
```

Do not modify model code unless the user explicitly asks for implementation.
