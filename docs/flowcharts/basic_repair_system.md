# Basic repair-agent system

```mermaid
flowchart TD
    A([Start timestep]) --> B[Observe damaged pipes]
    B --> C[Check repair capacity]
    C --> D{Which repair strategy is used?}
    D -- Baseline --> E[Choose random damaged pipes]
    D -- Priority --> F[Choose damaged pipes closest to elderly residents]
    E --> G[Repair selected pipes]
    F --> G
    G --> H[Recalculate water supply]
    H --> I([Continue to next timestep])
    I --> A

    classDef startend fill:#ffffff,stroke:#000000,color:#000000,stroke-width:2px;
    classDef process fill:#ffffff,stroke:#000000,color:#000000,stroke-width:1px;
    classDef decision fill:#ffffff,stroke:#000000,color:#000000,stroke-width:1px;
    class A,I startend;
    class B,C,E,F,G,H process;
    class D decision;
```

The repair capacity remains the same in both strategies. Only the pipe-selection rule changes.
