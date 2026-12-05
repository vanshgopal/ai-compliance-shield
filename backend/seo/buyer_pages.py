"""Buyer-intent programmatic SEO pages.

These target purchase-intent queries ("checker", "tool", "software", "audit",
"checklist", "risk assessment") rather than industry queries. They live on the
``/eu-ai-act-compliance-*`` slug space alongside industry pages.
"""

import json
import html

from .pages import _shell, _faq_html, BASE_URL, RELATED_BLOGS, OTHER_PAGES

PAGES = {
    "checklist": {
        "name": "EU AI Act compliance checklist",
        "h1": "EU AI Act Compliance Checklist — 15 Requirements, Scanned Automatically",
        "intro": (
            "The EU AI Act asks for a lot of groundwork: risk-management systems, data "
            "governance, technical documentation, record-keeping, human oversight, accuracy "
            "and cybersecurity. Walking a team through all 15 requirement areas manually "
            "takes weeks. A scanner checks your actual code and configuration against them "
            "and tells you exactly which items pass and which are missing."
        ),
        "sections": [
            ("What is on the compliance checklist",
             "The high-risk package covers: a risk-management system (Article 9); data-governance "
             "controls for training, validation and test data (Article 10); technical documentation "
             "(Article 11); automatic log-recording (Article 12); transparency and instructions "
             "(Article 13); human oversight, including a human who can override the system "
             "(Article 14); and accuracy, robustness and cybersecurity (Article 15). Providers also "
             "owe a quality-management system, an EU declaration of conformity and CE marking "
             "before market placement."),
            ("How an automated checklist is different",
             "A manual spreadsheet becomes stale the moment your code changes. An automated scan "
             "re-runs the checklist against your codebase, config files and model definitions every "
             "time, so the evidence matches reality. The result is a scorecard per requirement — "
             "with the specific files and lines that satisfy each item, and the gaps that need work."),
            ("Getting from checklist to compliant",
             "The checklist is step one. Fix gaps in priority order (high-risk gaps first), "
             "document each requirement with evidence, and re-scan so the report shows a closed "
             "loop. Regulators and auditors increasingly accept machine-generated evidence trails "
             "over hand-written claims."),
        ],
        "faqs": [
            ("Is the checklist free?",
             "The first scan is free and takes about 2 minutes. Paid plans cover recurring scans, "
             "full dashboards and remediation planning."),
            ("Does it reflect the omnibus deferrals?",
             "Yes. The rules engine reflects the current timelines under Regulation (EU) "
             "2026/1744, including the December 2027 high-risk date."),
            ("What if we are not high-risk?",
             "The scan still surfaces transparency duties such as chatbot disclosure and deepfake "
             "labelling, so limited-risk teams can close those cheap wins too."),
        ],
    },
    "audit": {
        "name": "EU AI Act audit",
        "h1": "EU AI Act Audit — An Automated Technical Compliance Audit in Minutes",
        "intro": (
            "A real EU AI Act audit checks your system against the Act's technical requirements, "
            "not just your paperwork. Doing that manually means code reviews, documentation hunts "
            "and a consultant's invoice. An automated audit scans the same surface — code, "
            "configuration, dependencies, APIs — in minutes and produces an evidence-based report "
            "you can hand to an auditor."
        ),
        "sections": [
            ("What a technical audit actually checks",
             "A useful audit verifies: how the system manages risk and logs decisions, whether "
             "training data has governance and provenance, whether technical documentation exists "
             "for each model, whether outputs are traceable and auditable, whether a human can "
             "override the system, and whether accuracy, robustness and cybersecurity measures are "
             "present in the code. Each check should resolve to evidence, not opinions."),
            ("Manual vs automated audit",
             "Manual audits are thorough but slow, expensive and snapshot-based — they test one "
             "point in time. Automated audits are fast, repeatable and continuous, and can be "
             "re-run after every deploy. The best setup is an automated first pass that flags "
             "deviations, then a human auditor signs off on the evidence."),
            ("What the report should contain",
             "Your audit report should list each requirement, the evidence found (files, config, "
             "dependencies), the pass/fail verdict, and a prioritized remediation plan. That is "
             "exactly the format the scanner produces — a board-ready summary plus a deep "
             "technical annex."),
        ],
        "faqs": [
            ("Does this replace a human auditor?",
             "No. The scan does the technical evidence-gathering. A qualified professional signs "
             "off on legal conformity and, where needed, the formal conformity assessment."),
            ("How long does an audit take?",
             "The automated scan runs in about 2 minutes. Recurring plans keep the evidence "
             "current automatically."),
            ("What is the cost?",
             "A free scan gives you a first-pass audit report. Paid plans add full dashboards, "
             "remediation planning and recurring audits."),
        ],
    },
    "software": {
        "name": "EU AI Act compliance software",
        "h1": "EU AI Act Compliance Software for AI Teams: Features and Pricing",
        "intro": (
            "EU AI Act compliance software can support different parts of a compliance programme, "
            "from policy management and risk workflows to technical evidence reviews. AI Compliance "
            "Shield focuses on one specific part: a first-pass technical scan of supported source-code "
            "and configuration files to help AI teams identify potential gaps for human review."
        ),
        "sections": [
            ("What to look for in EU AI Act compliance software",
             "Start with your actual needs. Some organisations need a governance workspace for policies, "
             "roles, approvals and evidence registers. Engineering teams may also need technical checks "
             "that inspect supported source files, configuration and dependencies. Confirm which tasks "
             "a product performs itself, which require manual input, and which require qualified legal "
             "or conformity-assessment support."),
            ("What AI Compliance Shield is designed to do",
             "AI Compliance Shield reviews supported project files for technical signals such as AI and "
             "machine-learning libraries, model or inference patterns, dependency information and selected "
             "configuration risks. It produces a score and remediation-oriented findings to help a team "
             "decide what to investigate next. It is a technical first-pass tool, not a complete AI "
             "governance management system."),
            ("Plans and one-time pricing",
             "The Free plan includes one scan per month. Paid access is purchased once: Starter is €99 "
             "for 6 months, Professional is €199 for 12 months, and Enterprise is €349 for 5 years. "
             "Review the pricing page for the current feature limits and support included with each plan."),
            ("Who may find a technical scanner useful",
             "The scanner is intended for developers, AI product teams, startups and SaaS businesses that "
             "want an initial technical review of supported code and configuration. It can support teams "
             "building or supplying AI systems for EU markets, including teams based outside the EU; "
             "whether the Act applies depends on the facts and scope rules for the particular system."),
            ("What a scanner cannot replace",
             "A source-code scan cannot establish every fact needed for legal risk classification, prove "
             "that an organisation meets every applicable obligation, or issue a conformity assessment "
             "or certification. Combine technical findings with intended-purpose analysis, organisational "
             "records, human review and qualified legal advice where required."),
        ],
        "faqs": [
            ("Is AI Compliance Shield a full AI governance platform?",
             "No. It focuses on a technical first-pass review of supported source-code and configuration "
             "files. It does not replace policy management, organisational governance, legal advice or "
             "a formal conformity assessment."),
            ("How much does it cost?",
             "The Free plan includes one scan per month. Paid plans are one-time payments: €99 for "
             "6 months, €199 for 12 months, or €349 for 5 years."),
            ("Does it classify my AI system as high-risk?",
             "No. The scan surfaces technical signals and potential gaps. Risk classification depends "
             "on the system's intended purpose, context of use and applicable legal criteria."),
            ("Should I upload secrets or personal data?",
             "No. Remove passwords, API keys, access tokens, personal data and other sensitive material "
             "before submitting project files. Review the Privacy Policy for details about data handling."),
        ],
    },
    "tool": {
        "name": "EU AI Act code scanner",
        "h1": "EU AI Act Code Scanner for Source Code and Configuration",
        "intro": (
            "AI Compliance Shield is a technical first-pass EU AI Act code scanner for AI teams, "
            "developers and SaaS businesses. It reviews supported source-code and configuration files "
            "for technical signals, potential gaps and remediation opportunities. The result is intended "
            "to guide further engineering and compliance review; it is not legal advice or certification."
        ),
        "sections": [
            ("What this EU AI Act compliance tool checks",
             "The scanner reviews supported project files for AI and machine-learning libraries, model "
             "training and inference patterns, dependency information and selected configuration risks. "
             "It helps teams find technical evidence that may be relevant to their review. It does not "
             "infer every legal obligation from code alone."),
            ("What you receive after a scan",
             "The scan provides a score, technical findings and remediation-oriented information in a "
             "report. Use those findings to identify files and areas that need attention, assign an "
             "engineering owner, gather supporting documentation and decide which issues need deeper "
             "assessment. Treat the score as a technical signal, not a legal compliance verdict."),
            ("How to run a first technical scan",
             "Choose a supported scan method and submit the project files or source location accepted by "
             "the scanner. The current upload guidance lists Python, JavaScript, TypeScript, Java, Go and "
             "other supported formats. Remove passwords, API keys, access tokens and personal data before "
             "submitting files. Review the findings with the people responsible for the AI system."),
            ("Who should use an EU AI Act scanner",
             "The tool is designed for software developers, AI engineering teams, startups and SaaS "
             "businesses that want an initial review of technical signals in their projects. It can be "
             "used by teams operating inside or outside the EU. Whether the EU AI Act applies to a "
             "particular provider, deployer or system depends on the Act's scope and the facts of use."),
            ("What the score does and does not mean",
             "A score summarises the scanner's technical checks; it does not prove that a system is "
             "compliant, determine its legal risk category, or replace required documentation, governance "
             "or conformity assessment. Use the report as one input to a wider review of intended purpose, "
             "risk, data, transparency, human oversight and operational controls."),
            ("Free access and paid plans",
             "The Free plan includes one scan per month. If your team needs more scanning capacity or "
             "additional features, paid access is available as a one-time payment: Starter €99 for "
             "6 months, Professional €199 for 12 months, and Enterprise €349 for 5 years. See the "
             "pricing page for the current plan details."),
        ],
        "faqs": [
            ("Is this EU AI Act compliance tool free?",
             "A Free plan is available and includes one scan per month. Paid plans provide additional "
             "access and features; the pricing page lists the current limits."),
            ("Does the tool certify EU AI Act compliance?",
             "No. It identifies technical signals and potential gaps in supported files. It does not "
             "provide legal advice, determine every applicable obligation or issue certification."),
            ("Does the tool decide whether my system is high-risk?",
             "No. Risk classification depends on intended purpose, context of use and the relevant "
             "provisions of the Act. Have the classification reviewed by a suitably qualified person."),
            ("Which programming languages are supported?",
             "The current upload guidance lists Python, JavaScript, TypeScript, Java, Go and other "
             "supported formats. Check the scan form for the accepted files and methods."),
            ("How should I prepare files for scanning?",
             "Remove passwords, API keys, access tokens, personal data and other sensitive information "
             "before submitting files. Read the Privacy Policy for information about data handling."),
        ],
    },
    "risk-assessment": {
        "name": "EU AI Act risk assessment",
        "h1": "EU AI Act Risk Assessment — Is Your AI System High-Risk?",
        "intro": (
            "Everything in the EU AI Act flows from one question: which risk tier is your AI "
            "system in? Prohibited, high-risk, limited-risk, or minimal-risk. Getting the "
            "classification wrong — especially under-calling high-risk — is the most expensive "
            "mistake you can make. Here is how to assess your tier, and how to verify it with "
            "a scan."
        ),
        "sections": [
            ("The four tiers at a glance",
             "Prohibited: practices banned outright — social scoring, manipulative deception, "
             "real-time public biometric identification, and the 2026 additions for non-consensual "
             "intimate imagery and CSAM. High-risk: AI in critical infrastructure, education, "
             "employment, essential services, law enforcement, migration and other Annex III "
             "areas, or AI that is a safety component of regulated products. Limited-risk: "
             "transparency duties only, e.g. chatbots and deepfakes. Minimal-risk: the rest — "
             "no mandatory obligations."),
            ("How to tell if you are high-risk",
             "Ask two questions. First: does your system fall under Annex I (a safety component "
             "of, or itself, a regulated product)? Second: does it fall under Annex III (a listed "
             "sensitive use, e.g. credit scoring, CV screening, biometric identification, "
             "education scoring)? If either is yes, you are high-risk unless an exception applies "
             "— and the burden of proving an exception sits with you."),
            ("Verify your tier with evidence",
             "A spreadsheet guess is not evidence. Scan the codebase so the classification is "
             "backed by the actual system: what risk-management hooks exist, what data feeds the "
             "model, what automated decisions it makes, and how outputs are logged and overridden."),
        ],
        "faqs": [
            ("Can a tool classify my tier?",
             "A scanner gives you an evidence-backed initial classification based on your code, "
             "config and use-case patterns. Final classification for regulated products still "
             "needs professional sign-off."),
            ("Is limited-risk really safe?",
             "Limited-risk means transparency duties — and chatbot disclosure and deepfake "
             "labelling are enforceable now, so 'not high-risk' is not 'no obligations'."),
            ("When do high-risk rules apply?",
             "Under the 2026 omnibus, Annex III high-risk systems face obligations from December "
             "2027 (Annex I products from August 2028). That gap is your runway to comply."),
        ],
    },
    "technical-documentation": {
        "name": "EU AI Act technical documentation",
        "h1": "EU AI Act Technical Documentation — Generate Your Dossier Automatically",
        "intro": (
            "Article 11 requires a technical documentation file for high-risk systems before "
            "market placement. It must cover the system's intended purpose, architecture, data, "
            "risk-management measures and verification results. Writing it by hand is slow; "
            "generating it from your actual codebase is fast and far harder to challenge."
        ),
        "sections": [
            ("What must be in your technical file",
             "The dossier includes: a general description (intended purpose, input/output, "
             "deployers), a detailed architecture and development process description, training/"
             "validation/test data descriptions and governance, monitoring and logging design, "
             "accuracy and robustness evidence, risk-management measures, and instructions for "
             "use. Providers must keep it up to date and available to authorities."),
            ("Why the documentation must match the code",
             "Auditors cross-check the dossier against the shipped system. A documentation file "
             "that describes features your code does not implement is worse than no file at all — "
             "it looks like an attempt to mislead. Evidence generated from the actual codebase "
             "survives that check."),
            ("Automating the generation",
             "An automated pipeline reads the repo and drafts each dossier section directly from "
             "code, config and metadata: architecture from the module graph, model definitions "
             "from config, data handling from the data layer, and logging from the observability "
             "hooks. You review and sign, instead of writing from scratch."),
        ],
        "faqs": [
            ("Do we still need a lawyer?",
             "Yes — for the legal conformity assessment and declaration of conformity. The "
             "generator handles the technical evidence layer."),
            ("Is the dossier graded?",
             "The scan scores each required documentation element so you know which sections are "
             "missing before an inspector does."),
            ("Can it stay current?",
             "Recurring plans regenerate the dossier on every scan, so the file matches the "
             "latest deployed code."),
        ],
    },
}


def buyer_slugs() -> list:
    return sorted(PAGES.keys())


def build_page(key: str):
    import html as _h
    data = PAGES[key]
    slug = f"eu-ai-act-compliance-{key}"
    url = f"{BASE_URL}/{slug}"
    brand_suffix = " | AI Compliance Shield"
    meta_title = f"{data['name']}{brand_suffix}"
    if len(meta_title) > 60:
        meta_title = data["name"]

    # Use a concise, page-specific description without appending boilerplate
    # that pushes the snippet beyond typical search-result lengths.
    description = " ".join(data["intro"].split())
    if len(description) > 155:
        description = description[:152].rsplit(" ", 1)[0].rstrip(" ,;:-") + "…"

    jsonld = json.dumps({
        "@context": "https://schema.org",
        "@type": "WebPage",
        "name": data["h1"],
        "description": description,
        "publisher": {"@type": "Organization", "name": "AI Compliance Shield"},
        "mainEntityOfPage": url,
    }, ensure_ascii=False, indent=2)

    intro_html = f"<p><strong>{_h.escape(data['intro'])}</strong></p>"
    sections_html = "".join(
        f"<h2>{_h.escape(head)}</h2><p>{_h.escape(body)}</p>" for head, body in data["sections"]
    )

    related_links = "\n".join(
        f'<p class="art-link"><a href="{u}">{label}</a></p>' for label, u in RELATED_BLOGS
    )
    related_links += "\n" + "\n".join(
        f'<p class="art-link"><a href="{url}">{label}</a></p>'
        for label, url in OTHER_PAGES
    )

    return _shell(
        meta_title=meta_title,
        description=description,
        keywords=f"EU AI Act {data['name']}, {data['name']} free, AI Act compliance scanner",
        canonical_url=url,
        jsonld=jsonld,
        tag_line="EU AI Act · Compliance tooling",
        h1=data["h1"],
        intro_html=intro_html,
        sections_html=sections_html,
        faq_html=_faq_html(data.get("faqs", [])),
        related_html=related_links,
    )