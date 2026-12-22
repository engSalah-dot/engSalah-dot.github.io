import { useEffect, useLayoutEffect, useState } from "react";
import {
  meta,
  summary,
  experience,
  training,
  projects,
  alsoOnGithub,
  skills,
  education,
  certifications,
  certificationsUrl,
  type Link,
} from "./content";

type Theme = "light" | "dark";

const useIsomorphicLayoutEffect = typeof window === "undefined" ? useEffect : useLayoutEffect;

function useTheme() {
  const [mounted, setMounted] = useState(false);
  const [theme, setTheme] = useState<Theme>(() => {
    try {
      const stored = localStorage.getItem("theme");
      if (stored === "light" || stored === "dark") return stored;
    } catch {
      /* private mode */
    }
    return "light";
  });

  useEffect(() => {
    document.documentElement.dataset.theme = theme;
    try {
      localStorage.setItem("theme", theme);
    } catch {
      /* ignore */
    }
  }, [theme]);

  useIsomorphicLayoutEffect(() => setMounted(true), []);

  return { theme, mounted, toggle: () => setTheme((t) => (t === "dark" ? "light" : "dark")) };
}

function Ext({ href, children }: { href: string; children: React.ReactNode }) {
  return (
    <a href={href} target="_blank" rel="noopener noreferrer">
      {children}
      <span className="arrow" aria-hidden="true">
        ↗
      </span>
    </a>
  );
}

function Section({ id, title, children }: { id: string; title: string; children: React.ReactNode }) {
  return (
    <section className="sec" id={id} aria-labelledby={`${id}-title`}>
      <h2 className="sec-title" id={`${id}-title`}>
        {title}
      </h2>
      {children}
    </section>
  );
}

function Links({ links }: { links: Link[] }) {
  return (
    <p className="proj-links">
      {links.map((l, i) => (
        <span key={l.href}>
          {i > 0 && <span className="sep" aria-hidden="true">·</span>}
          <Ext href={l.href}>{l.label}</Ext>
        </span>
      ))}
    </p>
  );
}

export default function App() {
  const { theme, mounted, toggle } = useTheme();

  return (
    <div className="page">
      <div className="topbar">
        <button
          className="theme"
          type="button"
          onClick={toggle}
          aria-pressed={mounted ? theme === "dark" : undefined}
          aria-label={mounted && theme === "dark" ? "Switch to light theme" : "Switch to dark theme"}
        >
          {mounted ? (theme === "dark" ? "Light" : "Dark") : "Theme"}
        </button>
      </div>

      <header className="masthead">
        <div className="id">
          <h1>{meta.name}</h1>
          <p className="role">{meta.role}</p>
          <ul className="contact">
            <li>
              <a href={`mailto:${meta.email}`}>{meta.email}</a>
            </li>
            <li>
              <Ext href={meta.github}>GitHub</Ext>
            </li>
            <li>
              <Ext href={meta.linkedin}>LinkedIn</Ext>
            </li>
            <li>
              <span className="place">{meta.location}</span>
            </li>
            <li>
              <a className="cv" href={meta.cv} download="Salah-Ebied-CV.pdf" type="application/pdf">
                Download CV
              </a>
            </li>
          </ul>
        </div>
        <img className="shot" src="salah-thumb.jpg" width={112} height={112} alt="Portrait of Salah Ebied" />
      </header>

      <main>
        <Section id="summary" title="Summary">
          <div className="prose">
            {summary.map((p) => (
              <p key={p}>{p}</p>
            ))}
          </div>
        </Section>

        <Section id="experience" title="Experience">
          {experience.map((j) => (
            <article className="entry" key={j.role}>
              <p className="when">{j.when}</p>
              <div>
                <h3>{j.role}</h3>
                <p className="org">{j.org}</p>
                <ul className="points">
                  {j.points.map((p) => (
                    <li key={p}>{p}</li>
                  ))}
                </ul>
              </div>
            </article>
          ))}

          <h3 className="sub">Training and programmes</h3>
          {training.map((t) => (
            <div className="entry tight" key={t.title}>
              <p className="when">{t.when}</p>
              <div>
                <p className="tline">
                  <span className="tname">{t.title}</span>
                  <span className="dim"> · {t.org}</span>
                </p>
                <p className="tn">{t.note}</p>
              </div>
            </div>
          ))}
        </Section>

        <Section id="projects" title="Projects">
          {projects.map((p) => (
            <article className="entry" key={p.title}>
              <p className="stack">{p.stack}</p>
              <div>
                <h3>{p.title}</h3>
                <p className="line">{p.line}</p>
                <Links links={p.links} />
              </div>
            </article>
          ))}

          <h3 className="sub">Also on GitHub</h3>
          <ul className="also">
            {alsoOnGithub.map((a) => (
              <li key={a.href}>
                <Ext href={a.href}>{a.title}</Ext>
                <span className="dim"> · {a.note}</span>
              </li>
            ))}
          </ul>
        </Section>

        <Section id="skills" title="Skills">
          {skills.map((s) => (
            <div className="skill" key={s.area}>
              <h3>{s.area}</h3>
              <p>{s.items}</p>
            </div>
          ))}
        </Section>

        <Section id="education" title="Education">
          <div className="edu">
            <div>
              <h3>
                {education.school} <span className="dim">· {education.former}</span>
              </h3>
              <p className="org">
                {education.degree} · {education.place}
              </p>
            </div>
            <dl className="facts">
              {education.facts.map((f) => (
                <div key={f.label}>
                  <dt>{f.label}</dt>
                  <dd>{f.value}</dd>
                </div>
              ))}
            </dl>
          </div>
        </Section>

        <Section id="certifications" title="Certifications">
          <ul className="certs">
            {certifications.map((c) => (
              <li key={c.name}>
                <span>{c.name}</span>
                <span className="dim mono-date">
                  {c.issuer} · {c.date}
                </span>
              </li>
            ))}
          </ul>
          <p className="certs-link">
            <Ext href={certificationsUrl}>Full certificate scans on Google Drive</Ext>
          </p>
        </Section>

        <Section id="contact" title="Contact">
          <div className="prose">
            <p>
              The fastest way to reach me is email. I am open to software engineering, AI/ML and verification
              roles.
            </p>
            <p className="contact-links">
              <a href={`mailto:${meta.email}`}>{meta.email}</a>
              <span className="sep" aria-hidden="true">·</span>
              <Ext href={meta.linkedin}>LinkedIn</Ext>
              <span className="sep" aria-hidden="true">·</span>
              <Ext href={meta.github}>GitHub</Ext>
              <span className="sep" aria-hidden="true">·</span>
              <a className="cv" href={meta.cv} download="Salah-Ebied-CV.pdf" type="application/pdf">
                Download CV
              </a>
            </p>
          </div>
        </Section>
      </main>

      <footer className="foot">
        <p>© 2026 Salah Ebied · {meta.location}</p>
        <p className="dim">Set in Space Grotesk and Source Serif 4. Built with React and TypeScript.</p>
      </footer>
    </div>
  );
}
