from flask import Flask, render_template_string

app = Flask(__name__)

# Add your real profile URLs before publishing.
LINKEDIN_URL = "https://www.linkedin.com/in/sanjay-jindal-a08176425/"
GITHUB_URL = "https://github.com/Jindalsanjay7931/My_first_project"

PAGE = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <meta name="description" content="Sanjay Jindal — Aspiring DevOps Engineer interested in AWS, Docker, Linux and GitHub.">
    <title>Sanjay Jindal | Aspiring DevOps Engineer</title>
    <style>
        :root {
            --bg: #0b0b0b;
            --text: #eeeae2;
            --muted: #aaa49a;
            --accent: #c5a878;
            --line: #292722;
            --max-width: 1080px;
        }
        * { box-sizing: border-box; }
        html { scroll-behavior: smooth; }
        body {
            margin: 0;
            background: var(--bg);
            color: var(--text);
            font-family: Inter, ui-sans-serif, system-ui, -apple-system,
                         BlinkMacSystemFont, "Segoe UI", sans-serif;
            line-height: 1.7;
        }
        a { color: inherit; text-decoration: none; }
        .wrap { width: min(var(--max-width), calc(100% - 48px)); margin: 0 auto; }
        header { border-bottom: 1px solid var(--line); }
        nav {
            min-height: 76px;
            display: flex;
            align-items: center;
            justify-content: space-between;
            gap: 24px;
        }
        .brand { font-size: 16px; font-weight: 650; letter-spacing: .08em; }
        .brand span { color: var(--accent); }
        .nav-links { display: flex; gap: 28px; color: var(--muted); font-size: 13px; }
        .nav-links a:hover, .text-link:hover { color: var(--accent); }

        .hero {
            min-height: 550px;
            display: flex;
            flex-direction: column;
            justify-content: center;
            padding: 92px 0 105px;
        }
        .availability {
            display: inline-flex;
            align-items: center;
            gap: 9px;
            color: #d9d2c5;
            font-size: 12px;
            letter-spacing: .04em;
            margin: 0 0 26px;
        }
        .availability::before {
            content: "";
            width: 7px;
            height: 7px;
            border-radius: 50%;
            background: #91ad83;
            box-shadow: 0 0 10px rgba(145, 173, 131, .35);
        }
        h1 {
            font-family: Georgia, "Times New Roman", serif;
            font-weight: 400;
            font-size: clamp(58px, 9vw, 100px);
            letter-spacing: -.055em;
            line-height: 1.02;
            margin: 0;
        }
        h1 span { color: var(--accent); }
        .role {
            margin: 25px 0 0;
            color: #d4cec4;
            font-size: clamp(17px, 2vw, 21px);
        }
        .intro {
            max-width: 630px;
            color: var(--muted);
            font-size: 15px;
            margin: 13px 0 0;
        }
        .actions { display: flex; flex-wrap: wrap; gap: 25px; margin-top: 32px; }
        .text-link {
            color: var(--text);
            font-size: 13px;
            border-bottom: 1px solid var(--accent);
            padding-bottom: 5px;
            transition: color .2s ease;
        }
        .text-link span { color: var(--accent); margin-left: 7px; }

        section { padding: 72px 0; border-top: 1px solid var(--line); }
        .kicker {
            color: var(--accent);
            text-transform: uppercase;
            letter-spacing: .17em;
            font-size: 10px;
            font-weight: 700;
            margin: 0 0 14px;
        }
        h2 {
            font-family: Georgia, "Times New Roman", serif;
            font-weight: 400;
            font-size: clamp(35px, 4vw, 48px);
            letter-spacing: -.035em;
            line-height: 1.15;
            margin: 0 0 18px;
        }
        .about-grid {
            display: grid;
            grid-template-columns: 1fr 1.2fr;
            gap: 65px;
            align-items: start;
        }
        .about-copy { max-width: 620px; color: var(--muted); font-size: 15px; margin: 2px 0 0; }
        .skills-intro { color: var(--muted); font-size: 14px; margin: -4px 0 25px; }
        .skills-list {
            display: flex;
            flex-wrap: wrap;
            gap: 10px;
            padding: 0;
            margin: 0;
            list-style: none;
        }
        .skills-list li {
            border: 1px solid var(--line);
            color: #ded8ce;
            padding: 9px 16px;
            font-size: 12px;
            letter-spacing: .03em;
        }
        .contact-row {
            display: flex;
            justify-content: space-between;
            align-items: end;
            gap: 30px;
        }
        .contact-copy { color: var(--muted); max-width: 510px; font-size: 14px; }
        footer {
            border-top: 1px solid var(--line);
            padding: 23px 0;
            color: #77736c;
            font-size: 11px;
            letter-spacing: .04em;
        }
        .footer-row { display: flex; justify-content: space-between; gap: 20px; }
        @media (max-width: 700px) {
            .wrap { width: min(100% - 36px, var(--max-width)); }
            nav { min-height: 70px; align-items: flex-start; flex-direction: column; justify-content: center; gap: 8px; }
            .nav-links { gap: 18px; flex-wrap: wrap; font-size: 12px; }
            .hero { min-height: auto; padding: 82px 0; }
            .about-grid { grid-template-columns: 1fr; gap: 12px; }
            section { padding: 58px 0; }
            .contact-row { align-items: flex-start; flex-direction: column; }
            .footer-row { flex-direction: column; gap: 6px; }
        }
    </style>
</head>
<body>
    <header>
        <nav class="wrap" aria-label="Main navigation">
            <a class="brand" href="#home">SANJAY <span>JINDAL</span></a>
            <div class="nav-links">
                <a href="#about">About</a>
                <a href="#skills">Skills</a>
                <a href="#contact">Contact</a>
            </div>
        </nav>
    </header>

    <main>
        <div class="wrap">
            <section class="hero" id="home" style="border-top: 0;">
                <p class="availability">Available for opportunities</p>
                <h1>Sanjay<br><span>Jindal.</span></h1>
                <p class="role">Aspiring DevOps Engineer</p>
                <p class="intro">
                    Curious, committed and always learning. I’m building my
                    foundation in cloud and DevOps, exploring how AWS, Linux,
                    Docker and GitHub come together to create reliable,
                    well-managed applications. I value consistency, practical
                    problem-solving and the opportunity to keep growing.
                </p>
                <div class="actions">
                    <a class="text-link" href="{{ linkedin_url }}">LinkedIn <span>↗</span></a>
                    <a class="text-link" href="{{ github_url }}">GitHub <span>↗</span></a>
                    <a class="text-link" href="#about">More about me <span>↓</span></a>
                </div>
            </section>

            <section id="about">
                <div class="about-grid">
                    <div>
                        <p class="kicker">01 / About</p>
                        <h2>Learning with purpose.<br>Growing through practice.</h2>
                    </div>
                    <p class="about-copy">
                        I’m Sanjay Jindal, an aspiring DevOps Engineer with an
                        interest in cloud infrastructure and the tools that
                        support modern software delivery. I enjoy learning by
                        doing, strengthening my technical fundamentals and
                        turning new concepts into practical projects. My goal
                        is to grow into an engineer who helps make deployments
                        smoother and systems more dependable.
                    </p>
                </div>
            </section>

            <section id="skills">
                <p class="kicker">02 / Skills</p>
                <h2>My technical toolkit</h2>
                <p class="skills-intro">Technologies I’m currently focused on learning and practising.</p>
                <ul class="skills-list">
                    <li>AWS</li>
                    <li>GitHub</li>
                    <li>Linux</li>
                    <li>Docker</li>
                </ul>
            </section>

            <section id="contact">
                <div class="contact-row">
                    <div>
                        <p class="kicker">03 / Contact</p>
                        <h2>Open to what’s next.</h2>
                        <p class="contact-copy">
                            I’m available for opportunities, meaningful
                            connections and conversations with people working
                            in DevOps and cloud engineering.
                        </p>
                    </div>
                    <div class="actions">
                        <a class="text-link" href="{{ linkedin_url }}">Connect on LinkedIn <span>↗</span></a>
                        <a class="text-link" href="{{ github_url }}">View GitHub <span>↗</span></a>
                    </div>
                </div>
            </section>
        </div>
    </main>

    <footer>
        <div class="wrap footer-row">
            <span>© 2026 Sanjay Jindal</span>
            <span>Built with Python & Flask</span>
        </div>
    </footer>
</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(
        PAGE,
        linkedin_url=https://www.linkedin.com/in/sanjay-jindal-a08176425/,
        github_url=https://github.com/Jindalsanjay7931/My_first_project,
    )


if __name__ == "__main__":
    # Bind to all interfaces so Docker can publish port 5002.
    app.run(host="0.0.0.0", port=5002, debug=False)

