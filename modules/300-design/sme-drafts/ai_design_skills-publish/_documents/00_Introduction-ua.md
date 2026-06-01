# Вступ до AI Skills: Робота з імовірнісним матеріалом

## Зсув парадигми: від конкретного до біоматеріалу

Коли компанії впроваджують нову AI Design Competency Matrix, найпоширенішим запереченням досвідчених дизайнерів є когнітивне: *Навіщо нам окремий набір навичок, якщо у нас уже є зрілий, перевірений індустрією UX-процес, що охоплює Discovery, Analysis, Ideation, Prototyping і Validation?*

Відповідь фундаментальна: ми не штучно перевинаходимо дизайн-пайплайн — ми адаптуємося до глибокого зсуву у фізиці нашого основного матеріалу.

Традиційний UX-дизайн працює з **детермінованим матеріалом**. Якщо користувач взаємодіє з системою і ініціює дію "A," інтерфейс і логіка гарантують передбачуваний, жорстко запрограмований екран або стан "B". Класичний дизайн-процес був розроблений саме для того, щоб відкривати, вдосконалювати й полірувати ці фіксовані, лінійні й передбачувані маршрути.

AI-дизайн, навпаки, працює з **імовірнісним матеріалом**. Коли користувач надсилає інструкцію або prompt "A," базова модель не виконує статичний рядок коду. Натомість вона генерує статистичний висновок. Результатом може бути точна відповідь "B," альтернативний варіант "C," повністю вигадана галюцинація або різка відмова, ініційована шарами safety alignment.

```
[Traditional UX: Deterministic]
User Input A ───► Static Code Logic ───► Guaranteed Output B

[AI UX: Probabilistic]
                                       ┌───► Accurate Response B
User Input A ───► Statistical Model ───┼───► Alternative Variation C
                                       ├───► Model Hallucination
                                       └───► Safety Guardrail Refusal
```

Уявіть архітектора, який 15 років опановував майстерність будівництва красивих, стабільних конструкцій із бетону й сталі. Раптом його просять будувати з живого біоматеріалу — організму, який дихає, реагує на середовище, зміщує вагу й динамічно росте сам по собі. Архітектор і далі займатиметься "Prototyping" та "Structural Validation," але його традиційні креслення, формули розрахунку навантажень і статичний toolset повністю провалять. Йому потрібні абсолютно нові компетенції, щоб керувати цим живим матеріалом, обмежувати й використовувати його.

AI Design Matrix виконує роль критичного **методологічного overlay**, який активується поверх традиційного UX lifecycle у момент, коли до нього додається імовірнісний алгоритм. Щоб зняти когнітивне навантаження й зробити ці sub-skills дієвими, необхідно чітко розрізнити дві окремі операційні парадигми: **AI as a Tool** versus **AI as a Material**.

---

## Два базові сценарії фреймворку

Щоб системно застосовувати матрицю, не перевантажуючи дизайн-організацію, будь-який проєктний scope необхідно класифікувати за одним із двох сценаріїв:

* **Scenario A: AI-Augmented Delivery (AI as a Tool):** Мета — розробити класичний детермінований продукт (наприклад, стандартний enterprise-дашборд для логістики) без AI-фіч під капотом. Алгоритми використовуються виключно за лаштунками як "екзоскелет" для автоматизації рутинної роботи дизайнера, максимізації швидкості й усунення ручних операцій.
* **Scenario B: AI-Native Product Design (AI as a Material):** Мета — спроєктувати середовище, кероване імовірнісними рушіями (наприклад, автономний multi-agent dispatch-асистент). Дизайнер безпосередньо відповідає за те, як поводиться алгоритм, як він реагує на збій, як комунікує невизначеність і як взаємодіє з операторами-людьми.

---

## Scenario A: AI-Augmented Delivery Pipeline (AI as a Tool)

У цьому сценарії традиційний UX-пайплайн залишається структурно незмінним. Дизайнер працює як лінійний виконавець, але використовує generative AI для радикального прискорення delivery. Когнітивне навантаження низьке, і на кожному фазі активується цільовий набір sub-skills:

### 1. Discovery & Analysis Phase

* **[3-1 AI Prompt Engineering](../_ready_to_levelup/sub-skills/3-1-ai-prompt-engineering.md):** Дизайнер відмовляється від ручних, поверхневих методів дослідження. Він складає просунуті семантичні prompts для отримання оглядів конкурентного ринку, синтезу сирих транскриптів інтерв'ю або очищення неструктурованих доменних даних у чисті content-брифи.
* **[3-4 AI Information Architecture](../_ready_to_levelup/sub-skills/3-4-ai-information-architecture.md):** Коли AI обробляє великі обсяги discovery-матеріалу, цей sub-skill структурує outputs — теґує теми інтерв'ю, організовує конкурентну аналітику, будує таксономію user pain points — щоб синтезований research залишався зручним для навігації й повторного використання командою.
* **[3-2 AI Semantic Risk Assessment](../_ready_to_levelup/sub-skills/3-2-ai-semantic-risk-assessment.md):** Після синтезу research за допомогою AI цей sub-skill оцінює, чи не вносять AI-згенеровані резюме, конкурентний аналіз або copy семантичних ризиків — упереджених формулювань, юридично чутливих тверджень або витоків конфіденційної інформації — перш ніж вони потраплять до проєктних документів або deliverables клієнту.

### 2. Ideation & Prototyping Phase

* **[2-1 AI-Generated Assets](../_ready_to_levelup/sub-skills/2-1-ai-generated-assets.md):** Дизайнер використовує AI image / asset-генератори (Midjourney, Firefly, Figma AI asset features) для генерації mood-board imagery, ілюстрацій, іконок, dummy data, copy. Ключовим є *Audit*-вимір — перевірка AI-згенерованих asset-ів на brand fit, technical quality, accessibility та IP / provenance risk до того, як вони потрапляють у дизайн-файл.
* **[2-2 AI-Generated UI Design](../_ready_to_levelup/sub-skills/2-2-ai-generated-ui-design.md):** Дизайнер генерує full UI / екрани (Day 1 / greenfield) інструментами Figma Make / Lovable / Builder.io / v0 і аудитує output проти дизайн-системи, accessibility, state coverage та content edge cases. Індустріальний термін: "Generative UI" / "GenUI". Day 2 production-connected ітерація → [4-3 Agent-Driven Design](../_ready_to_levelup/sub-skills/4-3-agent-driven-design.md).
* **[2-6 Design System AI Automation](../_ready_to_levelup/sub-skills/2-6-design-system-ai-automation.md):** Використовує AI-інструменти (Figma Make, Figma AI) для генерації варіантів компонентів, чернеток документації й оновлення design tokens у масштабі; прискорює внески в дизайн-систему без ручної роботи у Figma для кожного варіанту в межах проєкту.

### 3. Validation Phase

* **[8-2 Synthetic Persona Testing](../_ready_to_levelup/sub-skills/8-2-synthetic-persona-testing.md):** До того як виділяти бюджет на залучення реальних користувачів, дизайнер підключає ранні інтерактивні вайрфрейми до симульованих AI-user-моделей. Цей цикл швидкого тестування виявляє очевидні проблеми інформаційної ієрархії або навігаційні тупики за лічені хвилини.

### 4. Delivery Phase

* **[4-1 Agent-Ready Handoff](../_ready_to_levelup/sub-skills/4-1-agent-ready-handoff.md):** Дизайнер автоматизує процес handoff. Замість ручного малювання redlines, вимірювання відступів і написання об'ємних spec-аркушів він використовує AI documentation extensions для аналізу фінальних Figma-фреймів і миттєвої генерації вичерпних, чистих наборів документації.
* **[4-2 AI User Stories & Acceptance Criteria](../_ready_to_levelup/sub-skills/4-2-ai-user-stories-acceptance-criteria.md):** Доповнює handoff-специфікації acceptance criteria, прив'язаними до поведінки системи — визначає порогові значення якості output, контракти з fallback-поведінкою й edge-case-умови, які engineering верифікує перед відвантаженням навіть незначної AI-assisted фічі.
* **[3-3 Prompt Library Governance](../_ready_to_levelup/sub-skills/3-3-prompt-library-governance.md):** До delivery у проєкті накопичується набір prompts, використаних на фазах discovery, генерації й документування. Цей sub-skill забезпечує їх версіонування, рев'ю й архівування — запобігаючи prompt drift і дозволяючи команді відтворити або проаудитувати будь-який AI-згенерований артефакт проєкту.
* **[2-7 AI UX Debt Measurement](../_ready_to_levelup/sub-skills/2-7-ai-ux-debt-measurement.md):** Відстежує Edit Distance між AI-згенерованими дизайн-артефактами та їхніми виправленими людьми фінальними версіями впродовж lifecycle проєкту; виявляє, які AI-інструменти створюють приховане доопрацювання, й надає базову якісну метрику для майбутніх проєктів із тим самим toolset.
* **[2-5 AI Bypass Policies](../_ready_to_levelup/sub-skills/2-5-ai-bypass-policies.md):** Проєктує workflow-fallback для випадків, коли AI-інструментарій недоступний або видає непридатний output на критичному delivery gate; гарантує, що команда залишається незаблокованою без єдиної точки відмови в AI-assisted пайплайні.

---

## Scenario B: AI-Native Product Design Lifecycle (AI as a Material)

Коли сам продукт керується імовірнісним AI, традиційний підхід до дизайну несе масивні операційні й бізнесові ризики. Дизайнер має взяти на себе роль systems architect. Повна щільність AI Matrix активується, вбудовуючи спеціалізовані sub-skills хронологічно в lifecycle продукту:

```
┌────────────────────────────────────────────────────────────────────────┐
│               SCENARIO B: AI-NATIVE LIFECYCLE TIMELINE                   │
└────────────────────────────────────────────────────────────────────────┘
     │
     ├── 0. GOVERNANCE & COMPLIANCE FOUNDATION (continuous)
     │    ├── 1-2 AI Trust & Guardrail Design
     │    ├── 1-3 Responsible AI Governance
     │    └── 6-2 AI Risk & Compliance Audit
     │
     ├── 1. DISCOVERY & VIABILITY
     │    ├── 9-5 AI Business Case & ROI Strategy
     │    ├── 1-1 AI Feasibility Assessment
     │    ├── 3-5 AI Data Readiness
     │    ├── 9-2 AI-Driven Process Modernization
     │    └── 9-7 AI Transformation Strategy [Tier 2]
     │
     ├── 2. ANALYSIS & OPERATIONAL ARCHITECTURE
     │    ├── 9-1 AI Service Blueprinting
     │    ├── 9-3 Human-AI Hybrid Workflow Design
     │    ├── 9-4 Human-Agent Teaming Strategy
     │    ├── 5-4 Agentic Governance & Monitoring [Tier 2]
     │    ├── 5-5 Multi-Agent System Orchestration [Tier 2]
     │    └── 9-6 Agentic Enterprise Architecture [Tier 2]
     │
     ├── 3. IDEATION & INTERACTION PARADIGMS
     │    ├── 5-1 Conversational Happy-Path Design
     │    ├── 5-2 Conversational Sad-Path Design
     │    ├── 5-3 Multimodal AI Experience Design
     │    ├── 3-4 AI Information Architecture
     │    ├── 3-6 AI Content Governance
     │    ├── 3-2 AI Semantic Risk Assessment
     │    └── 2-5 AI Bypass Policies
     │
     ├── 4. PROTOTYPING, TRUST & SAFETY UI
     │    ├── 2-3 Explainable & Predictive AI UX
     │    ├── 6-1 AI Trust UI Patterns
     │    ├── 6-3 AI Safety & Defensive Design
     │    ├── 2-4 AI Behavioral Prototyping
     │    ├── 2-2 Generative UI (GenUI) Design
     │    └── 3-3 Prompt Library Governance
     │
     ├── 5. VALIDATION, TRUST CALIBRATION & TELEMETRY
     │    ├── 8-1 AI UX Evaluation Methods
     │    ├── 8-3 AI Red-Teaming & Edge Case Analysis
     │    ├── 8-4 AI Trust & Over-Reliance Measurement
     │    ├── 8-2 Synthetic Persona Testing
     │    ├── 7-1 Experience Telemetry & AI Feedback
     │    ├── 8-5 Continuous AI UX Evaluation
     │    └── 8-6 ML-UX Metric Alignment
     │
     └── 6. SPEC-DRIVEN DELIVERY
          ├── 4-1 Agent-Ready Handoff
          ├── 4-2 AI User Stories & Acceptance Criteria
          ├── 4-3 Agent-Driven Design
          ├── 4-4 AI-Augmented CI/CD Workflow
          ├── 2-6 Design System AI Automation
          ├── 2-7 AI UX Debt Measurement
          ├── 7-2 AI Performance & Compliance Dashboards
          ├── 7-3 HITL Interface Design [Tier 2]
          └── 7-4 Enterprise AI Feedback Architecture [Tier 2]
```

### Phase 0: Governance & Compliance Foundation

*(Виконується паралельно з моменту kick-off проєкту — не є дискретним послідовним кроком.)*

Ця фаза не є послідовною — вона активується на початку взаємодії й регулює всі подальші рішення. Перш ніж буде спроєктовано хоча б один екран або зафіксовано архітектуру, необхідно визначити регуляторний статус продукту, trust model і етичні обмеження. Пропуск цієї фази — найпоширеніша першопричина rescoping AI-продуктів і compliance failures.

* **[1-2 AI Trust & Guardrail Design](../_ready_to_levelup/sub-skills/1-2-ai-trust-and-guardrail-design.md):** Встановлює поведінкові правила й trust boundaries для AI-системи до початку імплементації — що AI дозволено робити автономно, як воно має виражати невизначеність, які disclosure patterns є обов'язковими й що вважається неприйнятним output, який необхідно заблокувати або передати людині.
* **[1-3 Responsible AI Governance](../_ready_to_levelup/sub-skills/1-3-responsible-ai-governance.md):** Картографує регуляторне середовище продукту (класифікація ризику за EU AI Act, зобов'язання з даних за GDPR, галузеві вимоги) й фіксує compliance posture проєкту до завершення scope — запобігаючи дизайн-рішенням, які сьогодні є відповідними, але стануть незаконними на момент launch.
* **[6-2 AI Risk & Compliance Audit](../_ready_to_levelup/sub-skills/6-2-ai-risk-compliance-audit.md):** Формує формальний, придатний до аудиту артефакт оцінки ризику, який governance- та юридичні стейкхолдери затверджують; оновлюється на кожному deployment milestone у міру розширення можливостей системи та обсягу оброблюваних даних.

### Phase 1: Discovery & Viability

Традиційний discovery картографує, чого *хочуть* користувачі. AI discovery має встановити, чи можуть дані та технологія це підтримати.

* **[9-5 AI Business Case & ROI Strategy](../_ready_to_levelup/sub-skills/9-5-ai-business-case-and-roi-strategy.md):** Дизайнер на початку разом із product management і фінансами визначає AI value proposition, переконуючись, що автоматизація певного workflow виправдовує високі обчислювальні витрати на model inference, й одразу закладає framework вимірювання після launch.
* **[1-1 AI Feasibility Assessment](../_ready_to_levelup/sub-skills/1-1-ai-feasibility-assessment.md):** Дизайнер зіставляє user pain points із реальними можливостями моделей, відкидаючи фічі, що звучать переконливо, але потребують теоретичних технологій або несуть неприйнятні правові ризики.
* **[3-5 AI Data Readiness](../_ready_to_levelup/sub-skills/3-5-ai-data-readiness.md):** Дизайнер проводить семантичний аудит наявної data infrastructure клієнта. Якщо клієнт хоче персоналізованого асистента, але його база даних не має структурної консистентності або семантичних тегів, дизайнер сигналізує про цей data gap ще до того, як буде намальовано перший екран.
* **[9-2 AI-Driven Process Modernization](../_ready_to_levelup/sub-skills/9-2-ai-driven-process-modernization.md):** Картографує наявні бізнес-процеси, які трансформуватиме AI-система, і формує поетапний план модернізації — визначаючи, які процеси перепроєктовуються, які автоматизуються, а які залишаються за людьми. Активується на Discovery, щоб узгодити бізнес- і технологічних стейкхолдерів щодо масштабу організаційних змін до початку дизайн-роботи.
* **[9-7 AI Transformation Strategy](../_ready_to_levelup/sub-skills/9-7-ai-transformation-strategy.md):** *(Tier 2)* Коли взаємодія є багаторічною AI transformation program, стратегічний roadmap і board-level framing розробляє Tier 2 AI Strategy Consultant на цій фазі; дизайн-команда працює в межах цього стратегічного frame на всіх наступних стадіях delivery.

### Phase 2: Analysis & Operational Architecture

Замість картографування ізольованого user journey дизайнер картографує колаборативну екосистему людина-машина.

* **[9-1 AI Service Blueprinting](../_ready_to_levelup/sub-skills/9-1-ai-service-blueprinting.md):** Дизайнер створює розширений service blueprint, де AI-модель розглядається як повноцінний, недетермінований актор із власним виділеним swimlane, що відображає backend-залежності, часи inference й операційні control points.
* **[9-3 Human-AI Hybrid Workflow Design](../_ready_to_levelup/sub-skills/9-3-human-ai-hybrid-workflow-design.md):** Дизайнер явно специфікує логіку handoff на рівні задач: які саме кроки AI виконує автономно, де за людиною зберігається право фінального рішення (Human-in-the-Loop), і які чіткі умови ініціюють ручне override.
* **[9-4 Human-Agent Teaming Strategy](../_ready_to_levelup/sub-skills/9-4-human-agent-teaming-strategy.md):** Іде на рівень глибше за hybrid workflow design: визначає організаційний framework того, як AI agents змінюють ємність і структуру людської команди — еволюцію ролей, повноваження на ескалацію, підзвітність за результат і наслідки для change management. Критично важливо для enterprise deployments, де AI замінює або доповнює значну частину відповідальностей людської команди.
* **[5-4 Agentic Governance & Monitoring](../_ready_to_levelup/sub-skills/5-4-agentic-governance-monitoring.md):** *(Tier 2)* Коли продукт містить автономні AI agents, цей sub-skill визначає їхню governance architecture — що агенти можуть робити самостійно, що вимагає людського затвердження, як логуються й аудитуються дії агентів і які умови ініціюють обов'язкове людське override.
* **[5-5 Multi-Agent System Orchestration](../_ready_to_levelup/sub-skills/5-5-multi-agent-system-orchestration.md):** *(Tier 2)* Проєктує coordination architecture для випадків, коли кілька AI agents передають завдання один одному — специфікує протоколи міжагентної комунікації, передачу контексту, обробку збоїв і шлях ескалації при порушенні оркестрації. Належить Tier 2 AI Experience Architect.
* **[9-6 Agentic Enterprise Architecture](../_ready_to_levelup/sub-skills/9-6-agentic-enterprise-architecture.md):** *(Tier 2)* Enterprise-scale дизайн того, як автономні agent-системи співіснують із IT governance, compliance model і операційними процесами організації; охоплює системні дизайн-рішення, що виходять за межі scope будь-якого окремого продукту.

### Phase 3: Ideation & Interaction Paradigms

Лінійні покрокові user flows замінюються імовірнісними interaction maps.

* **[5-1 Conversational Happy-Path Design](../_ready_to_levelup/sub-skills/5-1-conversational-happy-path-design.md):** Для conversational surfaces дизайнер структурує складні intent-репозиторії, dialogue trees і логіку збереження контексту, одночасно проєктуючи UX для streaming-доставки тексту й станів затримки.
* **[5-2 Conversational Sad-Path Design](../_ready_to_levelup/sub-skills/5-2-conversational-sad-path-design.md):** Дизайнер картографує неминуче складні failure flows — graceful refusals, коли запити виходять за межі scope, low-confidence routing і безшовний transfer of control від агента до живого оператора-людини.
* **[5-3 Multimodal AI Experience Design](../_ready_to_levelup/sub-skills/5-3-multimodal-ai-experience-design.md):** Дизайнер встановлює cross-modal orchestration patterns, визначаючи, як система грейсфулно балансує текстові, голосові, camera-inputs і динамічні UI card outputs у межах однієї user session.
* **[3-4 AI Information Architecture](../_ready_to_levelup/sub-skills/3-4-ai-information-architecture.md):** Проєктує knowledge structure, з якої AI-система здійснює retrieval — RAG taxonomies, content models, agent memory schemas. Якість цієї IA безпосередньо визначає якість AI output, що робить її design-side deliverable, який передує prompt engineering, а не engineering afterthought.
* **[3-6 AI Content Governance](../_ready_to_levelup/sub-skills/3-6-ai-content-governance.md):** Визначає content policies, стандарти якості output і редакційні правила для AI-згенерованого тексту в межах продукту; особливо важливо, коли продукт використовує кілька AI agents або генерує великі обсяги customer-facing content, де консистентність і brand voice мають системно дотримуватися.
* **[3-2 AI Semantic Risk Assessment](../_ready_to_levelup/sub-skills/3-2-ai-semantic-risk-assessment.md):** Оцінює, які теми, формулювання або патерни відповідей у output space моделі можуть завдати правових, репутаційних або safety-шкоди; оцінка безпосередньо впливає на conversational flow design — що AI говоритиме і не говоритиме, і що ініціює refusal або HITL ескалацію.
* **[2-5 AI Bypass Policies](../_ready_to_levelup/sub-skills/2-5-ai-bypass-policies.md):** Проєктує graceful degradation paths для випадків, коли AI-модель недоступна, повертає low-confidence outputs або досягає rate limits; гарантує, що продукт залишається функціонально цілісним і безпечним без активного AI-компонента.

### Phase 4: Prototyping, Trust & Safety UI

Інтерфейс має переключитися з відображення "ідеальних станів даних" на відображення внутрішньої імовірнісної впевненості системи в читабельному й контрольованому вигляді.

* **[2-3 Explainable & Predictive AI UX](../_ready_to_levelup/sub-skills/2-3-explainable-and-predictive-ai-ux.md):** Дизайнер створює pattern components, що відображають алгоритмічні прогнози, оцінки ризику й factor attributions, забезпечуючи прозорість і дієвість складних статистичних імовірностей для користувача.
* **[6-1 AI Trust UI Patterns](../_ready_to_levelup/sub-skills/6-1-ai-trust-ui-patterns.md):** Дизайнер інтегрує видимі disclosure badges, явні data provenance/citation panels і confidence visualizations, щоб користувачі могли точно калібрувати, наскільки варто довіряти конкретній генерації.
* **[6-3 AI Safety & Defensive Design](../_ready_to_levelup/sub-skills/6-3-ai-safety-defensive-design.md):** Дизайнер будує interface guardrails, явні кроки підтвердження для high-stakes AI recommendations і постійні fail-safe override mechanics для запобігання катастрофічним помилкам користувача.
* **[2-4 AI Behavioral Prototyping](../_ready_to_levelup/sub-skills/2-4-ai-behavioral-prototyping.md):** Для валідації цих logic layers дизайнер будує просунуті conditional prototypes, що фізично імітують реальні обмеження live-моделей — включно зі змінними затримками відповіді, streaming text і флуктуаційними confidence scores.
* **[2-2 AI-Generated UI Design](../_ready_to_levelup/sub-skills/2-2-ai-generated-ui-design.md):** Дизайнер прототипує full UI (Day 1 / greenfield) для AI-фічей через Figma Make / Lovable / Builder.io — генерує screens, що відображають повний діапазон model-output states (happy path, low-confidence fallback, refusal, error), а не лише average-case mockup. Індустріальний термін: GenUI.
* **[3-3 Prompt Library Governance](../_ready_to_levelup/sub-skills/3-3-prompt-library-governance.md):** У міру прогресу прототипування prompt library, що керує поведінкою AI, росте й диверсифікується. Версіонування, регулярність рев'ю та процедури rollback цієї бібліотеки стають design-side відповідальністю для забезпечення консистентності поведінки прототипу з запланованою виробничою поведінкою.

### Phase 5: Validation, Trust Calibration & Telemetry

Традиційне usability testing перевіряє, чи зручний інтерфейс для навігації. AI validation перевіряє, чи є система безпечною при непередбачуваній поведінці.

* **[8-1 AI UX Evaluation Methods](../_ready_to_levelup/sub-skills/8-1-ai-ux-evaluation-methods.md):** Надає методологічний framework для структурування повної програми валідації — вибору методу оцінки (heuristic evaluation, usability testing, edge case stress testing, synthetic testing, continuous post-launch evaluation), що застосовується на кожному milestone, і визначення критеріїв pass/fail для кожного.
* **[8-3 AI Red-Teaming & Edge Case Analysis](../_ready_to_levelup/sub-skills/8-3-ai-edge-case-error-analysis.md):** Дизайнер стрес-тестує прототип, навмисно атакуючи його out-of-distribution inputs, adversarial user behaviors і примусовими відмовами моделі для аналізу того, наскільки катастрофічно деградує experience.
* **[8-4 AI Trust & Over-Reliance Measurement](../_ready_to_levelup/sub-skills/8-4-ai-trust-over-reliance-measurement.md):** Дизайнер структурує конкретні тест-протоколи для вимірювання *over-reliance* — перевіряє, чи не приймають користувачі некритично неправильні або галюциновані AI outputs лише тому, що інтерфейс виглядає відполірованим і впевненим.
* **[8-2 Synthetic Persona Testing](../_ready_to_levelup/sub-skills/8-2-synthetic-persona-testing.md):** До залучення живих користувачів дизайнер підключає AI flows прототипу до симульованих AI-user-моделей для швидкого виявлення невідповідностей інтентів, збоїв обробки out-of-scope-запитів і помилок confidence calibration у сотнях синтетичних сесій.
* **[7-1 Experience Telemetry & AI Feedback](../_ready_to_levelup/sub-skills/7-1-experience-telemetry-ai-feedback.md):** Дизайнер вбудовує в продукт явну (thumbs up/down, edit controls) і неявну (dwell time, copy rates, ручні правки) feedback telemetry. Це замикає цикл, гарантуючи, що поведінка користувача безпосередньо повертається в ML pipeline для дотренування й оптимізації моделі.
* **[8-5 Continuous AI UX Evaluation](../_ready_to_levelup/sub-skills/8-5-continuous-ai-ux-evaluation.md):** Розширює валідацію за межі pre-launch фази в ongoing post-release моніторинг; визначає каденс, тригери й методи оцінки, що активуються при оновленні моделі, зміні патернів поведінки користувачів або появі нових failure modes у production.
* **[8-6 ML-UX Metric Alignment](../_ready_to_levelup/sub-skills/8-6-ml-ux-metric-alignment.md):** Гарантує, що метрики продуктивності ML-команди (precision, recall, latency percentiles) і метрики якості UX-команди (task success rate, trust score, Edit Distance) вимірюють одні й ті самі базові результати — запобігаючи тому, щоб ML-команда відвантажувала "покращення моделі", що ненавмисно деградують user experience.

### Phase 6: Spec-Driven Delivery

* **[4-1 Agent-Ready Handoff](../_ready_to_levelup/sub-skills/4-1-agent-ready-handoff.md):** Handoff більше не є статичним передаванням. Дизайнер надає machine-readable specs, структуровану markdown-документацію (`CONTEXT.md`, `SPEC.md`) і суворі Mermaid state diagrams, що обмежують і скеровують AI coding agents для забезпечення повної відповідності згенерованого коду задуманій системній логіці.
* **[4-2 AI User Stories & Acceptance Criteria](../_ready_to_levelup/sub-skills/4-2-ai-user-stories-acceptance-criteria.md):** Доповнює SPEC.md acceptance criteria, прив'язаними до поведінки системи — порогові значення confidence, умови тригера refusal, контракти з fallback-поведінкою й latency ceilings, які engineering верифікує перед мержем кожної AI фічі.
* **[4-3 Agent-Driven Design](../_ready_to_levelup/sub-skills/4-3-agent-driven-design.md):** Day 2 Design — дизайнер працює поряд з AI-агентами (Claude Code, Cursor, CodeMie), підключеними до Figma через MCP і до кодової бази через Storybook / Code Connect. Ітеративний production-дизайн через CLI/IDE, а не лише через Figma canvas.
* **[4-4 AI-Augmented CI/CD Workflow](../_ready_to_levelup/sub-skills/4-4-ai-augmented-cicd-workflow.md):** Інтегрує AI UX quality checks у CI/CD pipeline — автоматизоване visual regression testing, валідацію prompt behavior і перевірки відповідності spec запускаються при кожному deployment для виявлення регресій до їхнього потрапляння у production.
* **[2-6 Design System AI Automation](../_ready_to_levelup/sub-skills/2-6-design-system-ai-automation.md):** Обслуговування дизайн-системи після launch: AI генерує нові варіанти компонентів, поширює брендові оновлення й підтримує синхронізацію токенної документації в міру еволюції продукту — запобігаючи накопиченню design system debt протягом швидких AI release cycles.
* **[2-7 AI UX Debt Measurement](../_ready_to_levelup/sub-skills/2-7-ai-ux-debt-measurement.md):** Відстежує Edit Distance між AI-згенерованим кодом, copy і UI та їхніми виправленими людьми виробничими аналогами з часом; виявляє model drift, prompt regression і ділянки фіч, де AI-допомога погіршує, а не покращує якість.
* **[7-2 AI Performance & Compliance Dashboards](../_ready_to_levelup/sub-skills/7-2-ai-performance-compliance-dashboards.md):** Post-launch observability: дизайнер розробляє специфікації дашборда, які product management, compliance і operations використовують для ongoing моніторингу стану AI-системи, рівнів помилок і дотримання регуляторних порогових значень.
* **[7-3 HITL Interface Design](../_ready_to_levelup/sub-skills/7-3-hitl-interface-design.md):** *(Tier 2)* Проєктує human-in-the-loop review interfaces, що використовуються внутрішніми операторами для рев'ю, виправлення й затвердження AI-згенерованих outputs у масштабі; актуально, коли продукт містить шар human moderation, annotation або quality control, що повертається в навчання моделі.
* **[7-4 Enterprise AI Feedback Architecture](../_ready_to_levelup/sub-skills/7-4-enterprise-ai-feedback-architecture.md):** *(Tier 2)* Проєктує enterprise-scale інфраструктуру для маршрутизації виправлень користувачів, операційних сигналів і відрецензованих людьми outputs назад у ML training pipeline; замикає цикл покращення на організаційному масштабі, а не на рівні проєкту.

---

## Висновок

Зіставляючи AI Competency Matrix безпосередньо з цими двома операційними шляхами, матриця перестає бути перевантажуючим індексом абстрактних концепцій. Вона стає лінійним, гіперпрактичним інструментарієм. Це дозволяє дизайн-організації захищати швидкість delivery при використанні AI як інструменту (Scenario A), водночас забезпечуючи суворі архітектурні guardrails, необхідні для безпечного розгортання імовірнісних систем у масштабі (Scenario B).
