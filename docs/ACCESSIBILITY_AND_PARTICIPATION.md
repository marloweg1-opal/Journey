# Accessibility and Meaningful Participation

**Status: design doctrine and an honest account of present limits, not an accessibility certification.**

Journey's purpose is to help people remain oriented to their work, technology, history, and choices. Access and accessibility are a baseline and an expectation of the work, not an accommodation added after the fact. Accessibility is not an optional layer placed on top of governance. A system cannot genuinely preserve human agency if some people cannot understand its proposals, communicate a choice, or correct its decisions.

**Technical recognition is not meaningful participation.** Detecting an input, categorizing a communication attempt, or displaying a control is not enough. The person needs a usable way to understand, influence, refuse, revise, and verify what happens.

## What the current public prototype offers

The published Journey prototype provides a Python CLI, a local browser Navigator, bounded inspection and classification components, recorded operational evidence, policy contracts, and a non-mutating public demonstration. These are most directly usable by people with a compatible Windows and Python environment who can operate the supplied text and browser interfaces. Public documentation and source code also allow technically experienced reviewers to examine the design without giving Journey control of their machines.

The public repository does **not** establish a complete, accessibility-tested consumer application. Local development can be ahead of published code; unpublished local reports are not certification of public behavior.

## Who may be excluded or unable to participate meaningfully today

- **People using screen readers, switch access, voice control, or other assistive technology:** compatibility, accessible status announcements, focus behavior, and confirmation workflows have not been comprehensively tested or certified.
- **People who need nonvisual, reduced-motion, high-contrast, low-vision, or alternative presentations:** a visual Navigator does not itself prove that equivalent information and operations are available through every needed mode.
- **People whose communication does not fit a conventional text prompt or button:** the current interfaces do not establish support for every language, communication practice, alternative input, or augmentative and alternative communication (AAC) workflow.
- **People without the supported computer, resources, technical background, or authority to install local software:** a Windows-centered prototype and developer-oriented setup create material access barriers.
- **People whose context or intent Journey misclassifies:** recognizing a file or statement does not prove Journey understood its purpose; mistaken interpretations must remain reviewable, correctable, and subordinate to the person's choices.

These are limitations of the present program, distribution, or testing, **not limitations of the people involved**. Nor should an untested experience be described as inaccessible in every configuration; its actual compatibility remains to be established.

## Operating practice

When describing a capability or designing a new one:

1. State what works today, the context in which it was verified, and the people or workflows it currently serves.
2. Name the people and communication or interaction conditions for whom meaningful participation is unsupported, untested, or currently obstructed.
3. Separate **implemented**, **held**, **planned**, and **possible with additional contributors or tools**. Never promote a design aspiration into a shipped feature.
4. Preserve understandable explanations, explicit uncertainty, user correction, and choice; consent to observe is not consent to act or to retain personal information.
5. Invite feedback and collaboration without requiring someone to disclose a diagnosis, disability, or private personal records to establish that a barrier exists.
6. Treat participation as a design and evaluation criterion, not simply successful input detection or an impressive automation result.

## Directions for future work, not current feature claims

Evaluate keyboard-only and assistive-technology interaction, status and error announcements, contrast and motion alternatives, language and communication flexibility, readable approval plans, and ways to express uncertainty or refuse an operation. Test with people who actually use the relevant interaction methods. Preserve privacy and authority boundaries when adding new access paths.

### American Sign Language (ASL) — future work

**Status: not supported by the public prototype.** Journey does not presently translate continuous ASL or provide a signed-language response. It should be possible to participate without speaking or typing; ASL is a concrete direction for extending access, not a claim of implemented or verified functionality.

The proposed direction is an optional, participant-initiated camera interface that interprets continuous ASL into a reviewable request. A participant should be able to see or otherwise access the interpretation, correct or withdraw it, and separately authorize any action. An input method must not determine a participant's rights or authority.

Research and potential reuse:

| Candidate | What it offers | Open questions |
| --- | --- | --- |
| [MediaPipe](https://github.com/google-ai-edge/mediapipe) | Local visual landmark processing of hands, face and body | A component, not ASL translation; suitable model artifact licensing, hardware and performance |
| [SSVP-SLT](https://github.com/facebookresearch/ssvp_slt) | Research on continuous ASL-to-English translation | Noncommercial license; local Windows feasibility and real-world accuracy |
| [Sign-Speak](https://www.sign-speak.com/) | Deaf-owned company's proprietary sign recognition and translation service, including a developer API | External processing, consent, data handling, costs, license and fit with Journey's local-first design |
| [Sorenson OmniBridge](https://omnibridge.ai/) | Advertised offline ASL-to-English SDK for compatible AI PCs | Hardware and licensing compatibility, independent verification and accessible interaction |
| [FLEURS-ASL](https://arxiv.org/abs/2408.13585) | Sentence- and discourse-level evaluation material translated by Certified Deaf Interpreters | Suitable use permissions, scope and evaluation fit |

These are research leads, not endorsements, partnerships, installed dependencies or established accessibility outcomes. Alphabet, fingerspelling, or isolated-sign recognition alone is not continuous ASL translation. ASL conveys meaning through movement, facial expressions and context as well as hand shapes. Reliable, natural signing input and signed-language output need separate evaluation.

**Conditions for progress:** Seek Deaf-led expertise and meaningful involvement from fluent ASL users; assess language coverage and individual variation; establish appropriate permissions and licensing for models and evaluation materials; test realistic signing and correction scenarios. Prefer local processing, explicitly permission-gated camera use, no recording or transfer by default, and clear equivalents for reviewing, refusing, correcting and verifying the result. Do not require a participant to change their language merely to fit a prototype. Identify the specialist knowledge, hardware and implementation resources still needed rather than promising delivery before they exist.

See [Project Boundaries](PROJECT_BOUNDARIES.md), [Forward Architecture](JOURNEY_FORWARD_ARCHITECTURE.md), and [Public Checkpoint](JOURNEY_PUBLIC_CHECKPOINT.md) for technical responsibilities and verified scope.

**The boundaries of this program are not the boundaries of human possibility. Participation is the blessing.**

## Accessibility feature disclosure and task-based verification (November 2026)

Inspired by Apple's Accessibility Nutrition Labels, this project will maintain a **feature-by-feature disclosure** rather than treating an accessibility statement as proof of usability. Apple's App Store labels are a reference framework, not a certification or a claim that this project qualifies for an App Store label.

| Access feature | Current public evidence | Required verification before claiming support |
| --- | --- | --- |
| Screen reader / VoiceOver-equivalent on supported platforms | Not comprehensively verified | Navigate, understand, operate, and recover from every common workflow using a screen reader alone; verify focus order, names, roles, status and error announcements. On Windows, test applicable Windows screen readers rather than assuming Apple VoiceOver applies. |
| Voice control / speech input | Not comprehensively verified | Complete common workflows using voice commands alone, including approval, refusal, correction and recovery. |
| Larger text (including 200% scaling) | Not comprehensively verified | Test text scaling without clipped controls, hidden actions or lost content. |
| Dark interface | Visual presentation is not equivalent to verified accessibility | Verify functional readability and contrast in both dark and light presentations where offered. |
| Differentiate without color alone | Not comprehensively verified | Every essential state, warning and permission must also have text, shape, or another perceivable indicator. |
| Sufficient contrast | Not comprehensively verified | Measure text and control contrast against applicable WCAG criteria, including focus indicators. |
| Reduced motion | Not comprehensively verified | Honor reduced-motion preferences; retain equivalent meaning and functionality without nonessential animation. |
| Captions | Not comprehensively verified for any applicable media | Caption meaningful speech and relevant sounds in instructional or interactive media. |
| Audio descriptions / nonvisual equivalents | Not comprehensively verified for applicable visual media | Provide descriptions or equivalent access to essential visual information. |
| Keyboard, switch and alternative input | Not comprehensively verified | Complete common workflows without a pointer; verify focus visibility, logical order and absence of traps. |
| Continuous American Sign Language (ASL) input and signed output | Not supported; future research | Evaluate real signing, interpretation correction, user-controlled camera access, privacy, and independent task completion with Deaf ASL users. |

**Disclosure statuses:** Verified (with date, platform, version, assistive technology and tested tasks); Partial (state exactly which tasks work and fail); Untested; Not supported; Not applicable (with reason). No feature is promoted to Verified merely because an OS setting exists or an isolated control responds.

**Task-based acceptance:** For each release, enumerate common tasks, then test each relevant access mode *alone*, including onboarding, navigation, completing the primary task, reviewing and correcting mistakes, refusing or cancelling, understanding errors, and recovering safely. Record barriers, workarounds, affected participation, evidence and owners. Less common but important tasks must also be tracked; the label-style common-task threshold is a floor, not the whole accessibility commitment.

**Presentation independence:** Accessibility preferences adjust presentation and interaction without replacing the project's chosen visual identity or theme. Do not force a separate 'accessibility theme'. Provide accessible equivalents that preserve agency and meaning.

**Release discipline:** This section documents criteria and unknowns, not implementation. Keep production changes, deployment and permissions behind their existing acceptance and approval gates. Collect no disability or health information as a prerequisite for reporting an accessibility barrier.

Technology owes a specific duty to restore access where its design has left people behind. If we have missed something in that work, help us see it, so we can keep working to ensure no one is left behind.
