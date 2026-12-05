# System Diagrams

All diagrams below use Mermaid syntax and can be rendered by GitHub Markdown. They describe the deployed design at a logical level. The class diagram is conceptual; reconcile class names against the actual source code before treating it as a code-level UML diagram.

## 1. Use Case Diagram

```mermaid
flowchart LR
    User([Demonstration User])
    Maintainer([Project Maintainer])
    Evaluator([Lecturer / Evaluator])
    UC1((Enter customer data))
    UC2((Request churn prediction))
    UC3((View prediction result))
    UC4((Check API health))
    UC5((Review logs and metrics))
    UC6((Review project evidence))
    User --> UC1
    User --> UC2
    User --> UC3
    Maintainer --> UC4
    Maintainer --> UC5
    Evaluator --> UC4
    Evaluator --> UC6
```

## 2. Context-level Data Flow Diagram (DFD)

```mermaid
flowchart LR
    U[Demonstration User] -->|Customer feature values| S((Churn Prediction System))
    S -->|Class and model score| U
    S -->|Operational log events| CW[Amazon CloudWatch]
    M[Project Maintainer] -->|Monitoring review| CW
```

## 3. Level-1 Data Flow Diagram

```mermaid
flowchart TD
    U[User / Browser] -->|HTTPS form submission| FE[Frontend: HTML and JavaScript]
    FE -->|API request under /api/| NG[Nginx Reverse Proxy]
    NG -->|localhost:8000| API[FastAPI Service]
    API -->|Validated feature record| PP[Loaded preprocessing + model pipeline]
    PP -->|Prediction class and score| API
    API -->|JSON response| NG
    NG -->|Response| FE
    FE -->|Displayed result| U
    API -->|Application logs| LOG[CloudWatch Log Group]
    LOG --> MF[CloudWatch Metric Filters]
    MF --> DASH[Dashboard and Alarms]
```

## 4. Sequence Diagram — Prediction Request

```mermaid
sequenceDiagram
    actor User
    participant Browser as Frontend
    participant Nginx
    participant API as FastAPI
    participant Model as Random Forest Pipeline
    participant CW as CloudWatch Logs
    User->>Browser: Enter customer attributes
    User->>Browser: Submit prediction
    Browser->>Nginx: HTTPS request under /api/
    Nginx->>API: Proxy request to localhost:8000
    API->>API: Validate/parse request
    API->>Model: Predict score and class
    Model-->>API: Score and prediction
    API->>CW: Write request log event (if emitted by logger)
    API-->>Nginx: JSON response
    Nginx-->>Browser: HTTP response over TLS
    Browser-->>User: Display prediction result
```

## 5. Activity Diagram — User Prediction Workflow

```mermaid
flowchart TD
    A([Start]) --> B[Open HTTPS website]
    B --> C[Enter customer attributes]
    C --> D{Input valid?}
    D -- No --> E[Show validation/error feedback]
    E --> C
    D -- Yes --> F[Send request to API]
    F --> G{API response successful?}
    G -- No --> H[Show service error]
    H --> Z([End])
    G -- Yes --> I[Display churn class and model score]
    I --> Z
```

## 6. State Diagram — Prediction Request

```mermaid
stateDiagram-v2
    [*] --> Idle
    Idle --> Submitted: User submits form
    Submitted --> Validating: API receives request
    Validating --> Rejected: Invalid payload
    Validating --> Processing: Valid payload
    Processing --> Completed: Model returns result
    Processing --> Failed: Runtime/model error
    Completed --> [*]
    Rejected --> [*]
    Failed --> [*]
```

## 7. Conceptual Class Diagram

```mermaid
classDiagram
    class CustomerInput {
      +feature_values
    }
    class PredictionAPI {
      +health()
      +predict(input)
      +validate(input)
    }
    class PredictionService {
      +load_model()
      +predict_score(input)
      +apply_threshold(score)
    }
    class ModelArtifact {
      +pipeline
      +threshold
    }
    class RequestLogger {
      +log_request(event)
      +log_error(event)
    }
    CustomerInput --> PredictionAPI
    PredictionAPI --> PredictionService
    PredictionService --> ModelArtifact
    PredictionAPI --> RequestLogger
```

This diagram represents logical responsibilities, not verified class names in the repository. Replace it with a source-derived UML diagram if the evaluator expects exact classes and methods.

## 8. Component Diagram

```mermaid
flowchart TB
    subgraph Client[Client Layer]
      Browser[Browser]
      Frontend[HTML / JavaScript Frontend]
    end
    subgraph Host[Amazon EC2 Host]
      Nginx[Nginx]
      subgraph Container[Docker Container]
        API[FastAPI]
        Pipeline[Random Forest Pipeline]
      end
    end
    subgraph AWS[AWS Managed Services]
      ECR[Amazon ECR]
      CW[Amazon CloudWatch]
    end
    Browser --> Frontend
    Frontend --> Nginx
    Nginx --> API
    API --> Pipeline
    API --> CW
    ECR -. stores image .-> Container
```

## 9. Deployment Diagram

```mermaid
flowchart TB
    Internet((Internet / User Browser))
    DNS[DuckDNS Hostname]
    subgraph AWSRegion[ AWS Region: us-east-1 ]
      subgraph EC2[EC2 t3.small Instance]
        TLS[Nginx + TLS termination]
        FE[Static Frontend]
        Docker[Docker Runtime]
        API[FastAPI Container :8000]
        Model[Model Artifact]
        TLS --> FE
        TLS -->|Reverse proxy /api/| API
        API --> Model
      end
      ECR[Amazon ECR: customer-churn-api]
      CW[CloudWatch Logs / Metrics / Dashboard / Alarms]
    end
    Internet --> DNS --> TLS
    ECR -. image pull .-> Docker
    API --> CW
```

## 10. UI wireframe

See `../UI_UX_Design.md` for a content-level form/result wireframe and required screenshot checklist.
