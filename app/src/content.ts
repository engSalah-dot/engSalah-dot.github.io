export type Link = { label: string; href: string };

export const meta = {
  name: "Salah Ebied",
  role: "AI/ML engineering and digital verification",
  email: "salahebied82@gmail.com",
  github: "https://github.com/engSalah-dot",
  linkedin: "https://www.linkedin.com/in/salah-ebied-3138241b1",
  location: "Cairo, Egypt",
  cv: "Salah-Ebied-CV.pdf",
  title: "Salah Ebied · AI/ML engineering and digital verification",
  description:
    "Salah Ebied is a final-year electronics and communications engineering student in Cairo. Python backends, retrieval and machine learning systems, React front ends, and digital verification in SystemVerilog and UVM.",
};

export const summary = [
  "Final-year Electronics and Communications Engineering student at Capital University, graduating June 2027. Software-focused: Python backends, AI and retrieval systems, and a React and TypeScript front end, with hands-on digital verification in SystemVerilog and UVM.",
  "Seeking software engineering, AI/ML or verification roles.",
];

export type Job = { when: string; role: string; org: string; points: string[] };

export const experience: Job[] = [
  {
    when: "Oct 2026 to present",
    role: "Industry-sponsored graduation project: functional verification",
    org: "Si-Vision · Cairo",
    points: [
      "Functional verification of a MIPI CSI controller in SystemVerilog against a written specification, working alongside industry verification engineers.",
      "Completed a four-week digital verification training first: RTL, constrained-random stimulus, UVM and a full ALU environment with agent, scoreboard, reference model and regression.",
    ],
  },
  {
    when: "Oct 2026 to present",
    role: "Industry-sponsored graduation project: AI-assisted verification",
    org: "Sylvaris AI · Cairo",
    points: [
      "Developing CovCloseAI, a tool that accelerates coverage closure, in a team building AI orchestration for verification flows.",
    ],
  },
  {
    when: "Aug 2026 to present",
    role: "Team lead, AI hackathon: first place",
    org: "Instant & Orange Digital Center · Giza",
    points: [
      "Led a five-person team to first place with Hakeem AI, a RAG medical assistant for drug-drug interaction checking.",
      "Designed the ChromaDB retrieval over Egyptian Drug Authority and DDInter data, with a cited source behind every answer, and added voice input.",
    ],
  },
  {
    when: "Aug 2026 to Sep 2026",
    role: "NLP trainee: AI and technical lead, EduChat",
    org: "National Telecommunication Institute (NTI) · Giza",
    points: [
      "AI lead on a five-person team building a multimodal educational assistant: RAG over PDFs and video transcripts, Gemini as the primary model with a Groq fallback.",
      "Owned the ingestion pipeline and an educational podcast feature built on Gemini TTS.",
    ],
  },
  {
    when: "Oct 2024 to Sep 2025",
    role: "Machine learning instructor",
    org: "Pixels Helwan Student Branch",
    points: [
      "Delivered 8+ hands-on workshops, from data preprocessing to model building in Python and scikit-learn.",
      "Taught 30+ students, writing the practical exercises and preparing real datasets.",
    ],
  },
  {
    when: "Oct 2024 to present",
    role: "Academic and projects volunteer",
    org: "Pixels Helwan Student Branch",
    points: [
      "Coordinated project activities for over 50 team members and supported research across engineering topics.",
    ],
  },
];

export type Training = { when: string; title: string; org: string; note: string };

export const training: Training[] = [
  {
    when: "Aug to Sep 2026",
    title: "Generative AI and AI agents",
    org: "D-HUB × Orange Digital Center",
    note: "30-hour programme: agent architecture, LangChain, prompt engineering, memory and deployment.",
  },
  {
    when: "Jul to Aug 2026",
    title: "Machine learning and deep learning",
    org: "ITI · Smart Village",
    note: "Python for data science through supervised and unsupervised learning, CNNs and transfer learning.",
  },
  {
    when: "Apr to May 2026",
    title: "DeepX hackathon, AI competitor",
    org: "Microsoft Student Club · Nile University",
    note: "Arabic aspect-based sentiment system on MARBERTv2, micro F1 around 0.85.",
  },
  {
    when: "Apr to May 2026",
    title: "Machine learning",
    org: "National Telecommunication Institute (NTI)",
    note: "Regression, classification, model evaluation and data preprocessing.",
  },
  {
    when: "Sep to Oct 2025",
    title: ".NET developer",
    org: "Information Technology Institute (ITI)",
    note: "C#, .NET, object-oriented design, databases and web development.",
  },
  {
    when: "Aug to Sep 2025",
    title: "Cloud architecture trainee",
    org: "Information Technology Institute (ITI)",
    note: "Summer internship in cloud architecture at the ITI Suez Canal branch.",
  },
];

export type Project = { title: string; stack: string; line: string; links: Link[] };

export const projects: Project[] = [
  {
    title: "Hakeem AI, grounded drug-interaction assistant",
    stack: "Python · FastAPI · ChromaDB · RAG · Next.js",
    line: "A safety gate screens every question before retrieval, two-drug questions are answered only from evidence that names both drugs, and the system refuses otherwise. First place at the Instant × Orange Digital Center hackathon.",
    links: [
      { label: "Live demo", href: "https://hakeem-ai-sable.vercel.app" },
      { label: "Repository", href: "https://github.com/AMRYB/Hakeem-Ai" },
    ],
  },
  {
    title: "Gesture X, hand-gesture control of the mouse",
    stack: "React · TypeScript · FastAPI · OpenCV · MediaPipe",
    line: "MediaPipe landmarks feed an MLP that scored 99.19% test macro-F1 over 9,000 feature rows, with temporal stabilisation before any pointer action fires. All inference stays on the machine.",
    links: [{ label: "Repository", href: "https://github.com/engSalah-dot/Cat_Got_Your_Mouse" }],
  },
  {
    title: "Abstractive summarization of long conversations",
    stack: "PyTorch · Hugging Face · PEFT LoRA · Streamlit",
    line: "An encoder-decoder summarizer fine-tuned on SAMSum with LoRA, behind an app that chunks long documents. ROUGE-1 6.41, ROUGE-2 2.13, ROUGE-L 4.30 on the 819-sample test split.",
    links: [{ label: "Repository", href: "https://github.com/engSalah-dot/Text-Summarization" }],
  },
  {
    title: "RTL-Forge, an 8-bit ALU and its verification environment",
    stack: "SystemVerilog · UVM · QuestaSim",
    line: "A synthesizable 8-bit ALU, a directed testbench against its operation table, then a rebuilt UVM environment with generator, driver, monitor, scoreboard and reference model. The regression runs 1,000 checks, all passing.",
    links: [
      {
        label: "Repository",
        href: "https://github.com/engSalah-dot/8-Bit-ALU-RTL-Design-Directed-Verification",
      },
    ],
  },
  {
    title: "Chest X-ray pneumonia classifier",
    stack: "TensorFlow · Keras · scikit-learn",
    line: "A CNN over 5,216 chest X-rays: 91.8% test accuracy and 0.91 macro F1 on 624 held-out images, with Grad-CAM overlays.",
    links: [{ label: "Repository", href: "https://github.com/engSalah-dot/Deep-Learning-Projects" }],
  },
];

export const alsoOnGithub: { title: string; href: string; note: string }[] = [
  {
    title: "Transformer language model from scratch",
    href: "https://github.com/engSalah-dot/Transformer-LLM-From-Scratch",
    note: "attention, positional encoding, blocks and training loop written by hand",
  },
  {
    title: "Machine learning notebooks",
    href: "https://github.com/engSalah-dot/Machine-Learning-from-scratch-to-advanced",
    note: "regression, regularisation and classifier comparison",
  },
];

export const skills: { area: string; items: string }[] = [
  { area: "Languages", items: "Python, C/C++, TypeScript, SQL, MATLAB, SystemVerilog, Verilog" },
  {
    area: "Backend and data",
    items: "FastAPI, PostgreSQL, pgvector, ChromaDB, WebSockets, React, GitHub Actions, Git, Linux",
  },
  {
    area: "Machine learning",
    items: "PyTorch, TensorFlow, Keras, scikit-learn, Hugging Face, RAG, LLMs, NLP",
  },
  {
    area: "Verification",
    items: "UVM, constrained-random verification, functional coverage, testbench architecture",
  },
];

export const education = {
  school: "Capital University",
  former: "formerly Helwan University",
  degree: "B.Sc. Electronics and Communications Engineering",
  place: "Cairo, Egypt",
  facts: [
    { label: "Graduation", value: "June 2027, expected" },
    { label: "GPA", value: "3.2 / 4.0" },
    { label: "Military service", value: "Postponed" },
    {
      label: "Coursework",
      value: "Digital IC design (FPGA, VHDL), digital logic design, computer architecture, AI, control systems",
    },
  ],
};

export const certifications: { name: string; issuer: string; date: string }[] = [
  { name: "Natural Language Processing, 120 hrs", issuer: "NTI", date: "Aug to Sep 2026" },
  { name: "Computer Vision", issuer: "Kaggle", date: "Aug 2026" },
  { name: "Intro to Deep Learning", issuer: "Kaggle", date: "Aug 2026" },
  { name: "AI and Machine Learning Foundations, Level 1, 90 hrs", issuer: "ITI", date: "Jul to Aug 2026" },
  { name: "Machine Learning, 72 hrs", issuer: "NTI", date: "Apr to Jul 2026" },
  { name: "Generative AI with Large Language Models", issuer: "DeepLearning.AI", date: "May 2026" },
  { name: "Building LLM Apps", issuer: "NVIDIA", date: "2026" },
  { name: "Supervised and Unsupervised Machine Learning", issuer: "DeepLearning.AI", date: "2025" },
];

export const certificationsUrl =
  "https://drive.google.com/drive/folders/16ZKArtAyzAgJijBTuYoszIzDBsSzuIuG";
