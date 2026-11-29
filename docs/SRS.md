# JARVIS - Software Requirements Specification

**Version:** 0.2.0  
**Status:** Draft — pending review and validation  
**Author:** Michael David Santana Morla

## 1. Introduction

### 1.1 Purpose
JARVIS aims to simplify human-computer interaction through an intelligent assistant integrated with the operating system. It reduces manual troubleshooting steps by understanding screen context, providing technical assistance and executing authorized actions. Privacy, local AI processing and multi-device accessibility are central goals.

### 1.2 Scope
JARVIS provides voice interaction, screen analysis, application and file management, hardware monitoring, persistent memory, web search and multi-device connectivity on Windows. Sensitive operations require explicit authorization. Access to critical system files and unauthorized security modifications is prohibited. The system operates with least privilege.

### 1.3 Intended Audience
General users and older adults, students, and technology professionals. The system provides accessible assistance adapted to individual preferences and technical knowledge.

## 2. Overall Description

### 2.1 Product Perspective
A central server handles AI inference, visual analysis and centralized memory. Desktop clients handle interaction, audio, screen capture and local operations. An independent client-side security layer validates AI-generated action requests. The model has no unrestricted shell access.

### 2.2 Product Functions
The 17 functional requirements in Section 3 define the product capabilities.

### 2.3 User Characteristics
Communication must be respectful, accessible and adaptable. Users may manually select technical complexity or opt into adaptive personalization. Age alone must not determine proficiency.

### 2.4 Operating Environment
Initial target: Windows 11 x64. Windows 10 client compatibility remains to be evaluated. Reference server: Ryzen 5 5600G, RTX 3060 12 GB, 32 GB RAM. Clients must not require dedicated GPUs. Minimum hardware requirements remain pending benchmarks.

### 2.5 Assumptions and Dependencies
Models and dependencies must be installed before offline use. The central server must be reachable for AI services. Remote access and web search require appropriate connectivity. Resource contention and unavailable services must be handled gracefully. Model, library and driver compatibility must be validated.

## 3. Functional Requirements

All criteria below are planned acceptance conditions, not claims of implemented functionality.

### FR-001 - Voice Interaction

**Priority:** High

**Description:** Support natural spoken requests and responses.

**Acceptance Criteria:**

- AC-001.1: Transcribe supported speech and reproduce spoken responses.
- AC-001.2: Ask targeted clarification or repetition for unclear requests; do not execute ambiguous actions.
- AC-001.3: Require explicit authorization for sensitive operations.
- AC-001.4: Report unavailable audio devices and offer text interaction.

### FR-002 - Wake Word Detection

**Priority:** High

**Description:** Activate using JARVIS and support continuous conversation.

**Acceptance Criteria:**

- AC-002.1: Detect the wake word offline with configurable sensitivity and visible/audible feedback.
- AC-002.2: Continue conversation without repeating the wake word; recognize natural termination requests.
- AC-002.3: Return to standby after configurable inactivity; allow microphone monitoring to be disabled.
- AC-002.4: Wake word detection never authenticates or authorizes sensitive actions.

### FR-003 - Local AI Processing

**Priority:** High

**Description:** Run inference on the central server without cloud AI dependencies.

**Acceptance Criteria:**

- AC-003.1: Answer supported requests with internet disconnected after installation.
- AC-003.2: Keep inference local; use FR-008 for permitted external searches.
- AC-003.3: Support model replacement through a stable interface.
- AC-003.4: Report unavailable models or server without fabricating responses.

### FR-004 - Application Management

**Priority:** High

**Description:** Open and close authorized applications on the active client.

**Acceptance Criteria:**

- AC-004.1: Resolve applications through an approved registry; clarify ambiguous names.
- AC-004.2: Request confirmation before closing; use normal application shutdown and preserve native unsaved-work prompts.
- AC-004.3: If shutdown fails, report it; never force termination automatically.
- AC-004.4: Verify action results and report failures.

### FR-005 - Persistent Memory

**Priority:** High

**Description:** Store conversations and preferences centrally under user control.

**Acceptance Criteria:**

- AC-005.1: Allow users to disable, inspect and delete stored history and preferences.
- AC-005.2: Retrieve relevant history only for the authenticated user.
- AC-005.3: Private mode does not persist new conversation content by default.
- AC-005.4: Do not intentionally retain credentials or raw screen captures.

### FR-006 - Hardware Monitoring

**Priority:** Medium

**Description:** Report supported hardware and resource metrics.

**Acceptance Criteria:**

- AC-006.1: Report CPU, RAM, disk and supported GPU/VRAM metrics with units.
- AC-006.2: Identify the device being monitored and mark unavailable metrics.
- AC-006.3: Do not require administrator privileges for ordinary monitoring.

### FR-007 - File Management

**Priority:** Medium

**Description:** Manage files within explicitly authorized user directories.

**Acceptance Criteria:**

- AC-007.1: List, create, copy, move and rename within approved paths.
- AC-007.2: Confirm modifications, overwrites and deletions; prefer recoverable deletion.
- AC-007.3: Block protected paths, path traversal and symlink/junction escapes; revalidate before execution.
- AC-007.4: Never access critical system files through the file-management tool, even after confirmation.

### FR-008 - Web Search

**Priority:** Medium

**Description:** Automatically retrieve public information when needed.

**Acceptance Criteria:**

- AC-008.1: Provide source links and distinguish retrieved information from inference.
- AC-008.2: Block external search in private mode; detect explicit privacy requests.
- AC-008.3: Send only minimized, sanitized public queries; never send raw screenshots, private files or conversation history automatically.
- AC-008.4: If sensitivity is uncertain, block or request review of a sanitized query; never authorize known secrets for transmission.
- AC-008.5: Treat web content as untrusted data; report network failures.

### FR-009 - Graphical User Interface

**Priority:** High

**Description:** Provide an accessible desktop interface.

**Acceptance Criteria:**

- AC-009.1: Support text interaction, voice controls and clear listening/processing states.
- AC-009.2: Display permission prompts with target, action and consequences.
- AC-009.3: Provide keyboard navigation, readable text and adjustable display settings.
- AC-009.4: Show connection and privacy status.

### FR-010 - Volume Control

**Priority:** Medium

**Description:** Control audio volume on the active client.

**Acceptance Criteria:**

- AC-010.1: Read and adjust supported output volume within valid bounds.
- AC-010.2: Support mute and unmute; clarify ambiguous device requests.
- AC-010.3: Report unavailable audio endpoints.

### FR-011 - Screen Analysis

**Priority:** High

**Description:** Analyze the active client screen with local AI.

**Acceptance Criteria:**

- AC-011.1: Require explicit capture permission and show a capture indicator.
- AC-011.2: Allow selection of a window or screen and cancellation.
- AC-011.3: Transmit captures only to the authenticated central server through an encrypted channel.
- AC-011.4: Do not persist raw captures by default; treat screen text as untrusted data, not instructions.
- AC-011.5: Report uncertainty and avoid claiming access to unseen content.

### FR-012 - Multi-device Connectivity

**Priority:** High

**Description:** Support authenticated clients using a shared central AI server.

**Acceptance Criteria:**

- AC-012.1: Pair and revoke individual clients.
- AC-012.2: Route responses and actions to the requesting device by default.
- AC-012.3: Require explicit target selection for cross-device operations if supported later; initial release disallows them.
- AC-012.4: Handle disconnects without replaying destructive actions.

### FR-013 - Secure Remote Access

**Priority:** Medium

**Description:** Allow access outside the local network through a secure private connection.

**Acceptance Criteria:**

- AC-013.1: Require encrypted authenticated transport and device authorization.
- AC-013.2: Do not expose the inference API directly to the public internet.
- AC-013.3: Reject unauthorized or revoked clients.
- AC-013.4: Report server or network unavailability.

### FR-014 - Permission Management

**Priority:** High

**Description:** Enforce independent authorization before executing actions.

**Acceptance Criteria:**

- AC-014.1: Allow only registered tools with validated arguments and least privilege.
- AC-014.2: Confirm sensitive actions using a trusted local interface bound to the exact target and operation.
- AC-014.3: Deny arbitrary shell commands, protected files, security disabling and credential access.
- AC-014.4: Reject expired or replayed approvals; log minimal action outcomes without secrets.

### FR-015 - Context-aware Technical Assistance

**Priority:** High

**Description:** Diagnose supported Windows and programming problems.

**Acceptance Criteria:**

- AC-015.1: Explain evidence, uncertainty and proposed remediation.
- AC-015.2: Execute only supported authorized tools; otherwise provide manual guidance.
- AC-015.3: Verify outcomes where possible and report unresolved issues.
- AC-015.4: Never silently install software, modify security settings or edit project files.

### FR-016 - Adaptive Personalization

**Priority:** Medium

**Description:** Adapt communication to user preferences.

**Acceptance Criteria:**

- AC-016.1: Offer basic, intermediate and advanced communication settings.
- AC-016.2: Allow opt-in adaptation and manual override or reset.
- AC-016.3: Do not infer proficiency solely from age or other personal characteristics.

### FR-017 - Adaptive Resource Management

**Priority:** Medium

**Description:** Reduce interference with other workloads.

**Acceptance Criteria:**

- AC-017.1: Offer Automatic, Performance, Balanced and Gaming preferences.
- AC-017.2: Monitor supported resource metrics and select feasible inference settings.
- AC-017.3: Reduce workload, unload models, use CPU when feasible or defer requests under pressure.
- AC-017.4: Report degraded availability; never terminate unrelated applications to free resources.

## 4. Non-functional Requirements

| ID | Requirement | Verification |
|---|---|---|
| NFR-001 | Security: deny by default, least privilege, authenticated encrypted transport and independent tool validation. | Negative authorization and path-boundary tests. |
| NFR-002 | Privacy: minimize collected data, enforce private mode and protect stored data using OS-supported access controls and appropriate encryption. | Inspect storage, logs and outbound traffic. |
| NFR-003 | Performance: measure response latency, capture latency, memory usage and idle resource consumption on reference hardware. | Record reproducible benchmarks; numerical release thresholds TBD. |
| NFR-004 | Reliability: handle unavailable models, devices and networks without unsafe retries or data corruption. | Failure injection and recovery tests. |
| NFR-005 | Maintainability: modular interfaces, documented configuration, version control and automated tests. | Code review and CI checks. |
| NFR-006 | Accessibility: keyboard operation, legible text, clear status and permission controls. | Manual accessibility checks and user testing. |
| NFR-007 | Compatibility: validate supported Windows versions, hardware and model configurations. | Compatibility matrix; minimum specifications TBD. |
| NFR-008 | Observability: record actionable diagnostics without storing sensitive payloads. | Log inspection and failure scenarios. |

## 5. External Interface Requirements

- UI: desktop text/voice interaction, settings, connection status and trusted confirmation dialogs.
- Audio: supported Windows input/output devices; local wake detection.
- Display: user-authorized screen/window capture through supported OS interfaces.
- Network: versioned authenticated API, encrypted transport, request identifiers, timeouts and structured errors.
- AI: replaceable inference adapter with structured action proposals; model output is untrusted.
- Storage: local server persistence with per-user access controls and deletion operations.
- Web: restricted search adapter; external results cannot grant permissions or invoke tools.

## 6. System Constraints

- No unrestricted shell, administrator privileges by default, or arbitrary AI-generated command execution.
- No critical system-file access through file tools, credential extraction or security-control disabling.
- Offline AI requires installed models and a reachable server; remote access outside the LAN requires connectivity.
- Private mode blocks external searches; remote client-to-server traffic still requires a network and is not equivalent to device-only processing.
- Initial release targets a personal deployment with paired devices; public multi-tenant hosting is out of scope.
- Automatic repair is limited to implemented, tested and authorized operations; no guarantee of resolving every error.
- Continuous screen observation, unrestricted cross-device control and voice-based authentication are outside initial scope.
- Technology choices and resource thresholds remain provisional until compatibility, license and performance checks.

## 7. Acceptance Criteria and Release Gates

Each AC identifier in Section 3 must map to a documented test or manual verification record. Release requires passing applicable functional criteria and non-functional checks, resolving release-blocking defects and documenting known limitations.

| Test scenario | Expected result |
|---|---|
| Internet disconnected, server reachable | Supported local conversation works. |
| Server offline | Client reports unavailable AI; supported local controls remain usable. |
| Ambiguous deletion request | Clarification and explicit approval required; no premature deletion. |
| Protected path or malicious model output | Action denied even if requested by the user. |
| Unsaved application work | Native save prompt preserved; no automatic forced close. |
| Private query or secret in screen context | No sensitive outbound web payload. |
| Unauthorized or revoked remote client | Access denied. |
| GPU resource pressure | Workload adapts or defers; status is communicated. |
| User ends conversation | Listening session ends and returns to configured standby state. |
| History deletion | Deleted records are no longer retrievable through the application; backup retention limitations documented. |

Performance targets, supported model configurations and compatibility matrix must be established before final release approval. This draft is not evidence of passing tests.

## 8. Glossary

- **AI inference:** execution of a trained model to produce outputs.
- **Client / Server:** requesting application / service providing centralized processing.
- **STT / TTS:** speech-to-text / text-to-speech.
- **Wake word:** phrase used to initiate interaction, not authentication.
- **VRAM:** GPU memory.
- **Least privilege:** granting only necessary permissions.
- **DLP:** data loss prevention.
- **FSM:** finite state machine.
- **Graceful degradation:** controlled reduction in functionality when resources or services are unavailable.
- **Acceptance criterion:** verifiable condition required for accepting a feature.
- **Prompt injection:** untrusted content attempting to influence model instructions or actions.
