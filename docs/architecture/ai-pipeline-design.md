# AI Pipeline Design

## Pipeline Objective
The AI pipeline transforms classroom video into attendance and analytics outcomes through a deterministic sequence of stages.

## Pipeline Stages
1. Dataset Collection
   - Collect student images in the approved dataset hierarchy
   - Capture multiple head poses, brightness conditions, and blur conditions
2. YOLO Face Detection
   - Detect individual faces from camera frames and uploaded images
3. Face Alignment
   - Normalize detected faces to a canonical pose and size
4. Face Quality Check
   - Evaluate blur, lighting, occlusion, and image completeness
5. MiniFASNet Liveness
   - Detect spoof attempts and reject low-confidence impersonation samples
6. ArcFace Embeddings
   - Generate stable vector embeddings for each verified face
7. pgvector Search
   - Match embeddings against known student embeddings
8. Recognition
   - Associate the best match with a known student identity
9. Attendance
   - Record present, absent, missing, late, returned, or outside states
10. Analytics
   - Aggregate recognition performance and attendance outcomes

## Inference Workflow
```mermaid
flowchart TD
    A[Frame Intake] --> B[YOLO Face Detection]
    B --> C[Face Alignment]
    C --> D[Quality Scoring]
    D --> E[MiniFASNet Liveness]
    E --> F[ArcFace Embedding]
    F --> G[pgvector Similarity Search]
    G --> H[Recognition Decision]
    H --> I[Attendance Update]
    I --> J[Analytics & Notifications]
```

## Model Strategy
- YOLO Face for face detection and localization
- OpenCV-based preprocessing for normalization and standardization
- MiniFASNet for anti-spoofing and liveness verification
- ArcFace for embedding generation and recognition
- ONNX Runtime for inference speed and deployment simplicity

## Data Requirements
- Minimum dataset size: 100 images per student
- Diversity requirements: frontal, left, right, upward, downward, occluded, lighting variation
- Duplicate detection and metadata tagging
- Quality score thresholding for inclusion in enrollment

## Processing Rules
- Recognition is only accepted when detection, alignment, quality, and liveness checks pass
- Uncertain matches are marked unknown and require review
- Attendance records are idempotent and event-driven to avoid duplicates

## AI Governance
- Model versioning and artifact management
- Reproducible preprocessing settings
- Explicit handling of unknown identities
- Audit logs for all recognition outcomes and model evaluations
