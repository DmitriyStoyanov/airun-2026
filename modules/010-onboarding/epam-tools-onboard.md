----

также как github, cursor лицензии получасть

----

сначала гитхаб, потом курсор, потом  claude descktop (via codemie)

----
Description
As a CodeMie user, I want to connect Claude Desktop 3P through the CodeMie proxy as a first-class

claude-desktop
client so that I can use Desktop with my CodeMie access while preserving correct profile behavior, telemetry, diagnostics, conversation sync, and setup/troubleshooting guidance.

This functionality should make Claude Desktop 3P work consistently with CodeMie proxy flows and ensure Desktop-originated sessions are correctly discovered, attributed, measured, synchronized, and documented. It should also guide users when they attempt unsupported profile configurations and provide troubleshooting and reset instructions for previously configured non-CodeMie Desktop environments.

Preconditions of Use
CodeMie CLI is installed and available.
User has at least one active CodeMie SSO profile configured.
Claude Desktop 3P environment is available and can be connected through CodeMie proxy.
CodeMie proxy support for Desktop connection flow is available.
Telemetry ingestion and conversation sync pipelines are available for processing Desktop-originated sessions.
Documentation sources (
README.md
,

docs/COMMANDS.md
, CLI help) are available for update.

Scenarios of Use
1. Connect Claude Desktop using active CodeMie SSO profile by default
User runs
codemie proxy connect desktop
.

The command uses the current active CodeMie SSO profile by default.
Claude Desktop is connected through CodeMie proxy without requiring an explicit profile parameter.
2. Use one-run profile override
User runs
codemie proxy connect desktop --profile <name>
.

The provided profile is used only for that invocation as a one-run override.
Default active profile behavior remains unchanged for subsequent runs.
3. Reject non-CodeMie profiles with corrective guidance
User provides a non-CodeMie profile.
The command rejects that profile.
User receives corrective guidance and hints about valid profiles that can be used instead.
4. Discover and attribute Desktop sessions
Claude Desktop 3P sessions are routed through CodeMie proxy.
The platform discovers those sessions and attributes them as
claude-desktop
.

5. Collect Desktop telemetry and tool usage
Metrics collection works for Claude Desktop sessions.
Tool usage is captured not only for the initial Skill call but also for subsequent tool activity in the Desktop session.
6. Synchronize Desktop conversations
Conversation sync works for Claude Desktop sessions.
Final assistant responses are synchronized, not only intermediate thoughts or tool events.
7. Inspect Desktop diagnostics
User runs
codemie proxy inspect desktop
.

The command provides diagnostics for daemon state, Desktop session discovery, ingestion status, and sync readiness.
8. Run direct simulation for verification
A direct simulation script exists to validate Desktop telemetry processing and conversation sync behavior.
9. Use help and documentation
codemie --help
exposes Claude Desktop 3P setup at a high level.

README.md
and

docs/COMMANDS.md
explain connection flow, active profile behavior,

--profile
override, troubleshooting with

codemie proxy inspect desktop
, and reset steps for previously configured Anthropic subscription or other Gateway usage.

Affected Areas
CodeMie proxy Desktop connection flow
CodeMie SSO profile selection and validation
Claude Desktop 3P integration
Session discovery and client attribution
Telemetry and metrics collection pipeline
Tool usage tracking
Conversation sync pipeline
Proxy diagnostics / inspect command
Simulation and verification scripts
CLI help output
README.md
docs/COMMANDS.md
Acceptance Criteria
[ ]
codemie proxy connect desktop
uses the current active CodeMie SSO profile by default.

[ ]
--profile <name>
works as a one-run override for Desktop connection.

[ ] Non-CodeMie profiles are rejected with corrective guidance and valid profile hints.
[ ] Claude Desktop 3P sessions routed through CodeMie proxy are discovered and attributed as
claude-desktop
.

[ ] Metrics collection works for Desktop sessions.
[ ] Tool usage metrics are collected for Desktop sessions beyond the initial Skill call.
[ ] Conversation sync works for Desktop sessions.
[ ] Final assistant responses are synchronized for Desktop sessions, not only intermediate thoughts and tool events.
[ ]
codemie proxy inspect desktop
provides diagnostics for daemon state, Desktop session discovery, ingestion, and sync readiness.

[ ] A direct simulation script exists for Desktop telemetry processing and sync verification.
[ ]
codemie --help
exposes Claude Desktop 3P setup at a high level.

[ ]
README.md
documents how to connect Claude Desktop 3P.

[ ]
README.md
and/or

docs/COMMANDS.md
document active profile behavior.

[ ]
README.md
and/or

docs/COMMANDS.md
document the

--profile
override.

[ ]
README.md
and/or

docs/COMMANDS.md
document troubleshooting with

codemie proxy inspect desktop
.

[ ]
README.md
and/or

docs/COMMANDS.md
document reset steps when Claude Desktop was previously using Anthropic subscription or another Gateway.

Video Tutorial: "CodeMie and Claude Desktop" https://videoportal.epam.com/video/M7kKp3L7


---
DIAl, + how to get dial key 
---
там есть для проекта и есть для персонального использования https://support.epam.com/ess?id=sc_cat_item&table=sc_cat_item&sys_id=910603f1c3789e907509583bb001310c

---

New EPAM AI Support Bot in MS Teams Now Live!
We've launched an AI-powered chatbot service to assist you anytime. Simply click on the button and start chatting now. Do share your feedback afterwards. Your insights always help us improve our services.

Try Chatbot

EPAM Support Portal Logo
Action Required
Requests
Approvals
Digital Workplace
Outages
8
Knowledge
Enter your search keywords

Contact Us

Request DIAL API Key
Home Service Request Catalog Applications & Services Request DIAL API Key
Request DIAL API Key
NB: This form is fully automated. 

This catalog item allows you to obtain DIAL API Key that can be used to access various Large Language Models programmatically. It's API specification is quite close to Azure OpenAI, so in most cases you can use the same libraries (e.g. langchain) as if you were using Azure OpenAI directly - but with much more different models.
Please see the documentation:
* [AI DIAL API]
* [AI DIAL Documentation]
* [AI DIAL Public GitHub]

By default, API is accessible over EPAM VPN only. In case if you need other networking configuration - please contact SupportDIAL@epam.com after you got the API key.
Note: public SaaS IP addresses will NEVER be whitelisted.

 

Show More 
Request Information
Request title
Request DIAL API Key
What is your API usage pattern?

-- None --

Drop files to attach, or browse
Cmd/Ctrl + V to paste file from clipboard
Additional Information
Service Recipient
Illia Hrybko
228dc0491b1419501f7f553f7b4bcbcc
Urgency
Average

Average
Keep Informed
    
Contact person
Illia Hrybko
228dc0491b1419501f7f553f7b4bcbcc
Impact
User

User
Desired Resolution Date
YYYY-MM-DD HH:mm:ss
Location for Service Provision
Location
Europe - East/Poland/Lesser Poland Voivodeship/Krakow/Fabryczna, 1A
ddc6b4e847c3a51c018dbce4116d43a6
Region
Europe - East
e8df3b661bcb1150174140cfbb4bcb84
Country
Poland
bba4a030db6bcd1041c870b8f49619a0
City
Krakow, Lesser Poland Voivodeship
2fa46030db6bcd1041c870b8f49619bb
Office
Fabryczna, 1A
ddc6b4e847c3a51c018dbce4116d43a6
Floor
