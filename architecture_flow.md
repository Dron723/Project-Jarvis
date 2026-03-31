# Jarvis Project Architecture and Flow

This document explains the current architecture of the Jarvis project
after the refactor, the purpose of each layer, how events move through
the system, and how the design supports long-term growth.

---

## Overview

The project is now organized around a clean event-driven pipeline:

1.  **Detectors** listen for input from the outside world.
2.  **Raw events** are emitted in a normalized format.
3.  The **intent resolver** interprets those events.
4.  The **registry** decides which feature a resolved intent maps to.
5.  The **controller** executes the selected feature.
6.  **Services** provide reusable dependencies such as TTS or music
    playback.

This is a major improvement over the original version, where: -
`VoiceDetector` knew feature-specific command rules - `AppController`
hardcoded feature routing - feature knowledge was spread across multiple
files

Now the system is easier to extend, easier to debug, and much better
prepared for future AI-driven behavior.

---

## High-Level Flow

```mermaid
flowchart TD
    A[Microphone Input] --> B[InputListener]
    B --> C[ClapDetector]
    B --> D[VoiceDetector]

    C --> E[Raw Event: double_clap]
    D --> F[Raw Event: speech]

    E --> G[IntentResolver]
    F --> G

    G --> H[Feature Trigger Event]
    H --> I[FeatureRegistry]
    I --> J[Resolved Feature]

    J --> K[AppController]
    K --> L[FeatureContext]
    L --> M[Feature Execution]

    M --> N[StartupFeature]
    M --> O[OpenYouTubeFeature]

    P[Services Container] --> L
    P --> N
    P --> O
```

---

## Current Architectural Layers

### 1. Input Layer

The input layer is responsible for capturing live audio and passing it
to the appropriate detectors.

Main component: - `InputListener`

Responsibilities: - Starts the live audio stream - Sends audio data to
clap detection immediately - Queues audio chunks for voice processing on
a background thread - Forwards detected events to the controller
callback

This design is good because clap detection needs to be fast, while
speech recognition is heavier and should not block audio capture.

### 2. Detection Layer

The detectors do only one job: identify something from the incoming
signal.

#### ClapDetector

Responsible for: - measuring audio peaks - detecting clap timing -
deciding when a double clap happened

Output: - a raw `Event(type="double_clap", source="clap", ...)`

#### VoiceDetector

Responsible for: - running speech recognition through Vosk - extracting
recognized text from audio chunks

Output: - a raw
`Event(type="speech", source="voice", payload={"text": ...})`

Important design rule: - detectors should **not** decide which feature
to run - detectors should only detect and emit raw events

That separation is one of the biggest improvements in the refactor.

---

## 3. Event Model

The system now uses structured events instead of plain strings.

Example idea:

```python
Event(
    type="speech",
    source="voice",
    payload={"text": "open youtube"}
)
```

Why this matters: - easier debugging - easy to attach metadata - safer
scaling - allows timestamps, confidence scores, arguments, and future AI
interpretation

Using plain strings works early, but it becomes limiting very quickly
once the app becomes more intelligent.

---

## 4. Intent Resolution Layer

Main component: - `IntentResolver`

This layer takes raw events and decides what they mean in application
terms.

Examples: - `speech` event with text `"open youtube"` becomes a
`feature_trigger` event for `open_youtube` - `double_clap` becomes a
`feature_trigger` event for `startup`

This layer is important because it decouples: - signal detection from -
application meaning

That means the voice detector does not need to know anything about
YouTube, startup, or any future features.

### Why this is powerful

Today the resolver can use simple phrase matching.

Later it can be upgraded to: - regex matching - fuzzy matching -
multilingual normalization - confidence scoring - LLM or local AI intent
extraction

The rest of the app would not need to change much.

---

## 5. Registry Layer

Main component: - `FeatureRegistry`

The registry is the single source of truth for: - what features exist -
which voice phrases map to them - which raw event types map to them -
the feature instances themselves

Example responsibilities: - register `startup` - register
`open_youtube` - map `"open youtube"` to `open_youtube` - map
`"double_clap"` to `startup`

### Why the registry matters

Before the refactor, this knowledge was scattered: - some phrases were
in config - some logic was in `VoiceDetector` - some routing was in
`AppController`

Now everything feature-related can be managed from one place.

That means adding a new feature should eventually become:

1.  create a feature class
2.  register it

No controller branching. No detector special cases.

---

## 6. Controller Layer

Main component: - `AppController`

The controller is now the orchestration layer, not the business logic
layer.

Responsibilities: - create services - build the registry - construct the
resolver - start the listener - receive raw events - pass them through
the resolver - fetch the right feature from the registry - execute it
safely

This is a much better responsibility split than the earlier design,
where the controller had hardcoded `if event == ...` logic.

### Current execution idea

The controller: 1. receives a raw event from `InputListener` 2. sends it
to the `IntentResolver` 3. gets back a resolved feature trigger event 4.
extracts `feature_name` 5. asks the registry for the feature instance 6.
creates a `FeatureContext` 7. executes the feature in a safe background
thread

---

## 7. Services Layer

Main component: - `Services`

This is the shared dependency container.

Example contents: - TTS service - music service

Why it exists: - prevents wiring dependencies everywhere manually -
gives a clean place to add future shared utilities

Future service examples: - browser service - application launcher - OS
automation service - logger - AI service - memory/history service -
notification service

A service container keeps feature code cleaner and makes the system
easier to evolve.

---

## 8. Feature Layer

Each feature should expose a standard interface, typically via a base
feature contract.

Examples: - `StartupFeature` - `OpenYouTubeFeature`

Features are responsible for: - their own business logic - optional
internal cooldowns - using services when needed

Features should **not** care about: - microphone input - speech
recognition details - how event routing works

They should only care about: - "I was triggered, now perform my action"

That keeps the system modular.

---

## Detailed Event Flow

### Example 1: Double clap triggers startup

```mermaid
sequenceDiagram
    participant Mic as Microphone
    participant Input as InputListener
    participant Clap as ClapDetector
    participant Resolver as IntentResolver
    participant Registry as FeatureRegistry
    participant Controller as AppController
    participant Startup as StartupFeature

    Mic->>Input: audio frames
    Input->>Clap: process(audio)
    Clap-->>Input: Event(type="double_clap")
    Input-->>Controller: raw event
    Controller->>Resolver: resolve(event)
    Resolver->>Registry: resolve_event("double_clap")
    Registry-->>Resolver: "startup"
    Resolver-->>Controller: feature trigger event
    Controller->>Registry: get_feature("startup")
    Registry-->>Controller: StartupFeature
    Controller->>Startup: trigger(context)
```

### Example 2: Voice command opens YouTube

```mermaid
sequenceDiagram
    participant Mic as Microphone
    participant Input as InputListener
    participant Voice as VoiceDetector
    participant Resolver as IntentResolver
    participant Registry as FeatureRegistry
    participant Controller as AppController
    participant YouTube as OpenYouTubeFeature

    Mic->>Input: audio frames
    Input->>Voice: process(audio)
    Voice-->>Input: Event(type="speech", payload={"text": "open youtube"})
    Input-->>Controller: raw event
    Controller->>Resolver: resolve(event)
    Resolver->>Registry: resolve_phrase("open youtube")
    Registry-->>Resolver: "open_youtube"
    Resolver-->>Controller: feature trigger event
    Controller->>Registry: get_feature("open_youtube")
    Registry-->>Controller: OpenYouTubeFeature
    Controller->>YouTube: trigger(context)
```

---

## Why This Refactor Was the Right Move

### Before

The project worked, but the logic was tightly coupled: - detectors knew
app behavior - controller knew every feature - config contained
behavior-specific phrase lists - adding features required editing
multiple places

### After

The system is much cleaner: - detectors detect - resolver resolves -
registry maps - controller executes - features perform actions

This makes the project more maintainable and scalable.

---

## Long-Term Benefits

### Easier feature addition

New feature workflow becomes much simpler: 1. build feature class 2.
register feature 3. optionally add phrases or raw event bindings

### Better debugging

Because events are structured, you can inspect: - type - source -
payload - resolved feature name

### Easier future AI integration

An AI layer can sit inside or alongside the resolver without rewriting
detectors or features.

### Better multilingual support

You can attach multiple phrases to each feature cleanly.

### Better testing

Each layer can be tested independently: - detector tests - resolver
tests - registry tests - feature tests

---

## Recommended Folder Structure

```text
project/
  main.py
  config.py

  core/
    models.py
    services.py
    registry.py
    bootstrap.py
    intent_resolver.py
    executor.py

  audio/
    input_listener.py
    clap_detector.py
    voice_detector.py

  features/
    base.py
    startup_feature.py
    open_youtube_feature.py

  services/
    tts_service.py
    music_service.py

  ui/
    tray_app.py
```

This structure keeps architecture explicit and scales well as the
project grows.

---

## Suggested Next Improvements

### 1. Central executor

Instead of spawning raw threads for every feature trigger, introduce a
small shared executor using `ThreadPoolExecutor`.

Benefit: - avoids thread explosion - gives more control over concurrency

### 2. Shared cooldown utility

Move duplicate cooldown logic into a mixin or helper.

Benefit: - less repeated feature code - consistent cooldown behavior

### 3. Better phrase resolution

Improve the registry phrase matcher to support: - longest-match wins -
regex - fuzzy matching - confidence

### 4. Feature plugin loader

Eventually, allow feature modules to self-register or be
auto-discovered.

Benefit: - less manual bootstrap wiring - cleaner scaling to many
features

### 5. AI-backed resolver

Add a fallback intent parser using an LLM or local model when direct
phrase matching fails.

Benefit: - more natural voice interaction - flexible command
interpretation

### 6. Parameterized commands

Evolve feature triggers to support arguments.

Example: - `"open youtube and search lo-fi"` - `"play AC DC"` -
`"open vscode"`

This would likely extend the resolver to produce: - feature name -
arguments - metadata

---

## Core Design Principles Going Forward

1.  **Detectors should detect, not decide**
2.  **The resolver should interpret**
3.  **The registry should be the source of truth**
4.  **The controller should orchestrate, not hardcode business logic**
5.  **Features should focus only on their actions**
6.  **Shared dependencies should live in services**
7.  **Events should stay structured**

If these principles stay intact, the project can grow significantly
without turning messy.

---

## Practical Summary

The project has moved from a small hardcoded assistant demo toward a
real assistant architecture.

The most important shift is this:

**You no longer build the app around conditions and special cases.\
You build it around events, resolution, registration, and execution.**

That is the foundation you want for a long-term Jarvis-style system.

---

## Final Mental Model

Think of the system like this:

- The **microphone** hears the world
- The **detectors** identify what happened
- The **resolver** decides what it means
- The **registry** knows what exists
- The **controller** coordinates execution
- The **features** do the work
- The **services** support them

That is a clean, scalable architecture, and it gives you a strong base
for future features, automation, and AI integration.

---

## Actual Folder Structure (Current Project)

```text
project/
│
├── assets/
│
├── audio/
│   ├── clap_detector.py
│   ├── input_listener.py
│   └── voice_detector.py
│
├── core/
│   ├── bootstrap.py
│   ├── executor.py
│   ├── intent_resolver.py
│   ├── models.py
│   ├── registry.py
│   └── services.py
│
├── features/
│   ├── base.py
│   ├── open_youtube_feature.py
│   └── startup_feature.py
│
├── inputs/
│   └── AC DC - Shoot To Thrill.mp3
│
├── services/
│   ├── music_service.py
│   └── tts_service.py
│
├── vosk-model-small-en-us-0.15/
│
├── venv/
│
├── app.py
├── config.py
├── controller.py
├── main.py
├── tray_app.py
│
├── architecture_flow.md
├── README.md
├── test_voices.py
├── test.wav
├── voice.wav
└── .gitignore
```

---

## Notes on Structure

- **audio/** → All low-level input detection (clap + voice)
- **core/** → Brain of the system (registry, resolver, models,
  execution)
- **features/** → Individual actions Jarvis can perform
- **services/** → Shared utilities used by features (TTS, music, etc.)
- **inputs/** → Media/resources used by features
- **assets/** → UI-related resources (tray icon, etc.)
- **root files** → Entry points, config, and app wiring

This structure is already very close to a scalable assistant
architecture.

---

# Jarvis Project Architecture and Flow (Updated)

This document describes the current architecture of the Jarvis system,
including audio input, video gesture recognition, and the event-driven
pipeline that connects everything.

---

## Overview

Jarvis is built around a **multi-modal event-driven architecture**.

It supports:

- 🎤 Audio input (clap + speech)
- ✋ Video input (hand tracking + gestures)
- 🧠 Intent resolution
- 🧩 Feature execution

---

## High-Level Flow

```mermaid
flowchart TD
    A[Microphone] --> B[Audio InputListener]
    V[Camera] --> X[VideoListener]

    B --> C[ClapDetector]
    B --> D[VoiceDetector]

    X --> Y[HandDetector]
    Y --> Z[GestureDetector]

    C --> E[Raw Event]
    D --> E
    Z --> E

    E --> G[IntentResolver]
    G --> H[Feature Trigger Event]

    H --> I[FeatureRegistry]
    I --> J[Resolved Feature]

    J --> K[AppController]
    K --> L[FeatureContext]
    L --> M[Feature Execution]

    M --> N[StartupFeature]
    M --> O[OpenYouTubeFeature]
    M --> P[OpenVideoFeature]
```

---

## Core Architecture Layers

### 1. Input Layer

#### Audio Input

- InputListener
- Handles microphone and routes to detectors

#### Video Input

- VideoListener
- Handles webcam frames and routes to gesture pipeline

---

### 2. Detection Layer

Detectors only detect signals, they do NOT decide behavior.

#### HandDetector

- Uses MediaPipe
- Outputs landmarks and presence

#### GestureDetector

- Detects gestures using landmarks
- Uses smoothing and edge-trigger logic

---

## Gesture Detection Logic

Gestures are **edge-triggered**:

NO → YES = trigger\
YES → YES = ignore\
YES → NO = reset

Example:

open hand → nothing\
fingers close → trigger\
keep closed → no spam\
open again → reset\
close again → trigger

---

## Event Model

All inputs produce structured events:

Event(type, source, payload)

---

## Intent Resolver

Maps raw events to feature triggers.

Example:

gesture: hand_detected → open_video\
speech: "open youtube" → open_youtube

---

## Controller

Coordinates execution: - receives events - resolves intent - executes
features

---

## Features

- StartupFeature
- OpenYouTubeFeature
- OpenVideoFeature

---

## Folder Structure

project/ ├── audio/ ├── video/ ├── core/ ├── features/ ├── services/ ├──
assets/ ├── inputs/ ├── main.py ├── controller.py ├── config.py

---

## Final Mental Model

Microphone hears\
Camera sees\
Detectors recognize\
Resolver understands\
Controller executes\
Features act

---

This is a scalable foundation for a Jarvis-style assistant.
