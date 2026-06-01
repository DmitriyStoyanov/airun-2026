# Multimodal AI Experience Design

**Parent skill:** [Conversational Design](../skills/5-conversational-design.md)
**Entry level:** Applied

## Description

Designing experiences that combine text, image, audio, and video AI inputs and outputs. This sub-skill covers structuring user interactions where context is passed to AI systems through multiple modalities at the same time — and designing outputs that may arrive as generated images, spoken responses, or real-time video. Designers must think about modality selection, combination logic, and failure states across input and output channels.

**See also:** [5-1 Conversational Happy-Path Design](5-1-conversational-happy-path-design.md) — extends conversational interface design to multimodal AI contexts where inputs and outputs span text, image, audio, and video channels.

---

## Novice

> You've studied related concepts. No hands-on experience yet.
> Maps to: **Awareness** (theoretical)

### What you should know

- knowledge of what multimodal AI means: models that can receive and/or generate content across more than one format (text, image, audio, video)
- ability to recognize multimodal AI interactions in products — image upload in a chat interface, voice-to-text input with a visual response, AI-described photos for accessibility
- knowledge of the distinct user expectations for each modality: latency tolerance, attention demand, ambient vs. focused use
- ability to describe a scenario where using two modalities together (e.g., image + text) would improve task completion over either alone

### Practical tasks

| Task | Type | Complexity |
|---|---|---|
| Identify three existing products that use multimodal AI input or output; for each, note which modalities are combined and what user problem this solves | On-the-job activity | Low |
| Sketch a user journey for a product feature that lets a user photograph a problem (e.g., a broken appliance or a UI bug) and receive a text explanation from AI — note where each modality enters the flow | On-the-job activity | Low |

### Questions for self-check

- What distinguishes a multimodal AI experience from a product that simply supports multiple media types? — A multimodal AI experience uses AI to actively process, interpret, or generate content across more than one modality as part of the core interaction. A product that just displays images alongside text is not multimodal in this sense — the AI must be doing something with the modality.
- Why does modality selection matter for accessibility? — Different users have different modality access. Audio output excludes deaf users; image-only input excludes blind users; text-heavy interfaces strain users with reading difficulties. Multimodal design is also accessibility design — each additional modality can include one group while excluding another if not handled deliberately.

---

## Intermediate

> You have hands-on experience but often refer to documentation.
> Maps to: **Awareness** (applied with support)

### What you should know

- ability to design a single feature that uses two modalities and specify how context is passed between them — for example, a user uploads an image and the AI generates both a text description and a suggested action
- ability to map modality-specific failure states: what happens when voice input is misheard, when an uploaded image is too low-resolution for AI processing, or when the user's device lacks camera access
- knowledge of basic latency expectations across modalities and how to design loading states, progress indicators, and fallbacks for slower modalities like video generation
- ability to write modality-specific UX copy — alt text for AI images, spoken-word versions of visual alerts, captions for AI video output

### Practical tasks

| Task | Type | Complexity |
|---|---|---|
| Design the interaction flow for an AI assistant that accepts both voice and text input — specify how the system handles simultaneous or ambiguous input, and what the visual feedback looks like during voice processing | On-the-job activity | Medium |
| Create a failure state map for a product feature that uses image input: list what can go wrong at each stage (capture, upload, AI processing, output) and design a recovery path for each | On-the-job activity | Medium |
| Write UX copy for an AI feature that generates both an image and a text caption — include the alt text for the generated image, a loading message, and an error state when generation fails | On-the-job activity | Low |

### Questions for self-check

- How do you decide which modality should be primary when designing a multimodal feature? — Start with the user's context: where they are, what they're doing, what device they're using, and what cognitive load they're under. The primary modality should be the one that creates the least friction for the most users in the intended context. Secondary modalities should augment, not require attention.
- What is a graceful degradation path in a multimodal context? — It is the designed fallback when a modality is unavailable: voice falls back to text, image generation falls back to a templated placeholder, video falls back to a static image with a caption. Graceful degradation ensures the core task is still completable even when one channel fails.

---

## Advanced

> You have confident hands-on experience.
> Maps to: **Applied**

### What you should know

- ability to independently design end-to-end multimodal AI experiences — specifying modality selection rationale, input/output channel mapping, context carry-over between turns, and all failure states
- ability to design context-passing logic between modalities: how information from one modality informs AI behavior in another (e.g., an uploaded floor plan shapes subsequent text recommendations)
- ability to run usability testing on multimodal AI features and identify specific modality-origin usability problems — distinguishing AI output quality issues from interaction design issues
- knowledge of how multimodal context windows work and how to design prompts or interfaces that efficiently use text + image context together without exceeding model limits

### Practical tasks

| Task | Type | Complexity |
|---|---|---|
| Design a multimodal AI feature for a domain-specific tool (e.g., a field inspector app using photo + voice, or a medical assistant combining image and text input) — produce annotated wireframes covering the full flow including errors, loading states, and zero-data states | On-the-job activity | High |
| Conduct a moderated usability test on a multimodal AI prototype; write a findings report that separates interaction design issues from AI output quality issues, with severity ratings | On-the-job activity | High |
| Specify the context handoff rules for an AI feature where a user's image input should persist and influence the next three text exchanges — document this as a design spec for the development team | On-the-job activity | Medium |

### Questions for self-check

- How does conversational context differ from multimodal context in terms of design complexity? — Conversational context carries meaning forward through text turns alone. Multimodal context requires the system to track and connect meaning across different formats — an image uploaded two turns ago must still influence the AI's response to a new text question. This requires explicit design decisions about what context persists, for how long, and how it is signaled to the user.
- What are the primary UX risks of voice output in a multimodal experience, and how do you mitigate them? — Voice output is ambient and transient — users cannot re-read it, and it intrudes in noise-sensitive contexts. Mitigation includes always offering a text equivalent, giving users control over voice on/off, keeping spoken responses short, and avoiding voice for content that users need to reference later (like confirmation numbers or instructions with multiple steps).

---

## Expert

> You have expert knowledge and can tutor others.
> Maps to: **System**

### What you should know

- ability to set multimodal design standards for a product or platform — defining which modality combinations are supported, how context carries between them, what the minimum failure-state coverage must be, and how accessibility requirements apply per modality
- ability to advise engineering and AI teams on the UX implications of multimodal model choices — including latency trade-offs, accuracy differences between modalities, and the effect of model updates on designed experiences
- ability to define a multimodal evaluation framework: how to measure task completion, modality preference, error recovery success, and perceived AI quality across input/output channels
- ability to lead cross-functional design work on novel multimodal patterns — generating design principles, reference flows, and playbooks that a team can apply independently

### Practical tasks

| Task | Type | Complexity |
|---|---|---|
| Define a multimodal design system for a platform team: specify supported modality combinations, interaction patterns per combination, minimum accessibility requirements, and the conditions under which each modality should be offered or withheld | On-the-job activity | Very High |
| Lead a cross-functional design sprint on a new multimodal capability — facilitate modality selection decisions with PM and engineering, produce a decision-documented design spec, and present the rationale to senior stakeholders | On-the-job activity | High |
| Write a multimodal UX evaluation framework: define the metrics, testing protocols, and success criteria for assessing a multimodal AI experience pre- and post-launch | On-the-job activity | Very High |

### Questions for self-check

- How do you evaluate whether a multimodal experience creates genuine value vs. adding complexity without benefit? — Test whether removing a modality degrades task performance or user satisfaction measurably. If a feature works just as well without the additional modality, the complexity cost is not justified. Expert-level evaluation compares task completion rates, error rates, and perceived effort across modality conditions.
- What organizational factors determine whether a product team can successfully maintain a multimodal AI experience long-term? — Long-term maintenance requires clear ownership of each modality's design and performance, monitoring pipelines that flag degradation per modality, and model update processes that re-validate multimodal interactions — since model updates can shift accuracy or latency differently across modalities. Teams without these structures tend to ship multimodal features that quietly degrade.
